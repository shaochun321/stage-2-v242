from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List
import json

BASE = Path(__file__).resolve().parent
V100_PATH = BASE / 'stage1_narrow_runtime_adjustment_branches_v100_analysis.json'


def clamp01(value: float) -> float:
    return max(0.0, min(1.0, round(value, 6)))


@dataclass(frozen=True)
class RuntimeEvent:
    step_id: str
    event_kind: str
    support_impulse: float
    semantic_impulse: float
    temporal_impulse: float
    anchor_impulse: float
    ambiguity_impulse: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class RuntimeWindow:
    step_id: str
    event_kind: str
    support_buffer: float
    semantic_buffer: float
    temporal_buffer: float
    anchor_stability: float
    competition_gate: float
    outcome: str
    internal_losses: Dict[str, float]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class RuntimeRun:
    probe_id: str
    target_object: str
    branch: str
    windows: List[RuntimeWindow]
    summary: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return {
            'probe_id': self.probe_id,
            'target_object': self.target_object,
            'branch': self.branch,
            'windows': [w.to_dict() for w in self.windows],
            'summary': self.summary,
        }


BASELINE_ONLY_EVENTS = [
    RuntimeEvent('C0', 'baseline_cover_seed', 0.72, 0.52, 0.72, 0.68, ambiguity_impulse=0.08),
    RuntimeEvent('C1', 'baseline_cover_alignment', 0.76, 0.60, 0.80, 0.76, ambiguity_impulse=0.05),
    RuntimeEvent('C2', 'baseline_cover_hold_1', 0.74, 0.64, 0.82, 0.78, ambiguity_impulse=0.03),
    RuntimeEvent('C3', 'baseline_cover_hold_2', 0.62, 0.62, 0.76, 0.74, ambiguity_impulse=0.03),
    RuntimeEvent('C4', 'baseline_cover_tail', 0.34, 0.55, 0.64, 0.58, ambiguity_impulse=0.05),
]

ALLOWED_INTERNAL_LOSSES = [
    'cross_window_consistency',
    'cross_level_agreement',
    'semantic_separator_drift',
    'anchor_stability_drift',
]
FORBIDDEN_INTERNAL_LOSSES = [
    'target_label_reward',
    'external_evaluator_reward',
    'opaque_rescue_bonus',
    'future_label_hindsight_term',
]


def _ratio(windows: List[RuntimeWindow], outcome: str) -> float:
    if not windows:
        return 0.0
    return round(sum(1 for w in windows if w.outcome == outcome) / float(len(windows)), 6)


def _loss_mean(windows: List[RuntimeWindow], loss_key: str) -> float:
    if not windows:
        return 0.0
    return round(sum(w.internal_losses[loss_key] for w in windows) / float(len(windows)), 6)


def _baseline_outcome(support: float, semantic: float, anchor: float, competition: float) -> str:
    if support >= 0.56 and semantic >= 0.58 and anchor >= 0.60:
        return 'phi_cover'
    if support >= 0.44 and (semantic < 0.54 or competition >= 0.30):
        return 'semantic_miss'
    return 'support_exit'


def run_baseline_only_adjustment_branch() -> RuntimeRun:
    support = semantic = temporal = anchor = competition = 0.0
    windows: List[RuntimeWindow] = []
    for event in BASELINE_ONLY_EVENTS:
        prev_support = support
        prev_temporal = temporal
        support = clamp01(0.18 * support + 0.50 * event.support_impulse + 0.20 * temporal + 0.12 * anchor)
        semantic = clamp01(0.20 * semantic + 0.80 * event.semantic_impulse)
        temporal = clamp01(0.18 * temporal + 0.82 * event.temporal_impulse)
        anchor = clamp01(0.18 * anchor + 0.35 * event.anchor_impulse + 0.47 * temporal)
        competition = clamp01(0.26 * competition + event.ambiguity_impulse + max(0.0, support - semantic) * 0.10)
        support = clamp01(support - 0.05 * competition)
        outcome = _baseline_outcome(support, semantic, anchor, competition)
        losses = {
            'cross_window_consistency': round(abs(support - prev_support), 6),
            'cross_level_agreement': round(abs(((support + semantic) / 2.0) - anchor), 6),
            'semantic_separator_drift': round(max(0.0, 0.58 - semantic), 6),
            'anchor_stability_drift': round(abs(anchor - prev_temporal), 6),
        }
        windows.append(
            RuntimeWindow(
                step_id=event.step_id,
                event_kind=event.event_kind,
                support_buffer=support,
                semantic_buffer=semantic,
                temporal_buffer=temporal,
                anchor_stability=anchor,
                competition_gate=competition,
                outcome=outcome,
                internal_losses=losses,
            )
        )
    summary = {
        'count': len(windows),
        'phi_cover_ratio': _ratio(windows, 'phi_cover'),
        'semantic_error_ratio': _ratio(windows, 'semantic_miss'),
        'support_exit_ratio': _ratio(windows, 'support_exit'),
        'support_buffer_mean': round(sum(w.support_buffer for w in windows) / len(windows), 6),
        'semantic_buffer_mean': round(sum(w.semantic_buffer for w in windows) / len(windows), 6),
        'temporal_buffer_mean': round(sum(w.temporal_buffer for w in windows) / len(windows), 6),
        'anchor_stability_mean': round(sum(w.anchor_stability for w in windows) / len(windows), 6),
        'internal_loss_mean': {
            'cross_window_consistency': _loss_mean(windows, 'cross_window_consistency'),
            'cross_level_agreement': _loss_mean(windows, 'cross_level_agreement'),
            'semantic_separator_drift': _loss_mean(windows, 'semantic_separator_drift'),
            'anchor_stability_drift': _loss_mean(windows, 'anchor_stability_drift'),
        },
    }
    return RuntimeRun(
        probe_id='baseline_semantic_core_probe',
        target_object='baseline-shell',
        branch='baseline_only_bounded_adjustment_branch',
        windows=windows,
        summary=summary,
    )


def build_analysis() -> Dict[str, Any]:
    v100 = json.loads(V100_PATH.read_text(encoding='utf-8'))
    v100_baseline = v100['runtime_adjustment_branches']['baseline_cover_repair_branch']
    run = run_baseline_only_adjustment_branch()
    summary = run.summary
    stable_cover_windows = 0
    current = 0
    for window in run.windows:
        if window.outcome == 'phi_cover':
            current += 1
            stable_cover_windows = max(stable_cover_windows, current)
        else:
            current = 0
    accepted = (
        stable_cover_windows >= 2
        and summary['semantic_error_ratio'] == 0.0
        and summary['phi_cover_ratio'] >= 0.4
        and summary['support_exit_ratio'] <= 0.6
    )
    analysis = {
        'protocol': 'stage1_baseline_only_bounded_runtime_adjustment_emulator_v101',
        'status': 'appendix_only_runtime_continuation',
        'lineage': {
            'authoritative_mainline': 'v62 raw/process-only candidate',
            'direct_parent': 'v100 narrow runtime-adjustment branches',
            'stage2_status': 'closed',
        },
        'reference_v100_baseline_branch': {
            'phi_cover_ratio': v100_baseline['branch_run']['summary']['phi_cover_ratio'],
            'semantic_error_ratio': v100_baseline['branch_run']['summary']['semantic_error_ratio'],
            'support_exit_ratio': v100_baseline['branch_run']['summary']['support_exit_ratio'],
            'stable_cover_windows': v100_baseline['delta_vs_v99_full_branch']['stable_cover_windows'],
            'accepted': v100_baseline['acceptance']['accepted'],
        },
        'baseline_only_runtime_adjustment': {
            'branch_run': run.to_dict(),
            'delta_vs_v100_baseline_branch': {
                'phi_cover_gain_vs_v100': round(summary['phi_cover_ratio'] - v100_baseline['branch_run']['summary']['phi_cover_ratio'], 6),
                'support_exit_reduction_vs_v100': round(v100_baseline['branch_run']['summary']['support_exit_ratio'] - summary['support_exit_ratio'], 6),
                'stable_cover_windows': stable_cover_windows,
            },
            'acceptance': {
                'accepted': accepted,
                'reasons': ([] if accepted else ['stable_cover_region_not_met']) + ([] if summary['semantic_error_ratio'] == 0.0 else ['semantic_miss_present']),
            },
            'reading': (
                'baseline-only bounded adjustment turns the old single cover window into a two-window cover region '
                'without creating new semantic miss, but still leaves a controlled support-exit tail.'
            ),
        },
        'why_this_status_happened': {
            'cold_reading': 'baseline lagged because its dominant burden behaved like semantic-core cover failure, while rotation behaved more like support-continuity failure.',
            'root_cause_tags': [
                'baseline_shell_semantic_burden',
                'rotation_shell_support_dominated',
                'pooled_slice_growth_repairs_support_exit_more_than_semantic_miss',
                'local_propagation_can_create_semantic_damage',
            ],
        },
        'self_supervision_boundary': {
            'allowed_internal_losses': ALLOWED_INTERNAL_LOSSES,
            'forbidden_internal_losses': FORBIDDEN_INTERNAL_LOSSES,
            'claim_boundary': 'no external seeing claim; no target-aware rescue; ledger-facing internal adjustments only',
        },
        'carried_forward_cold_reading': (
            'rotation moved first because it was support-bridge limited; baseline moved slower because it needed semantic-core cover repair '
            'rather than support-only widening.'
        ),
        'authoritative_reading': (
            'v101 isolates baseline and shows that a bounded baseline-only adjustment can create a stable two-window cover region '
            'without semantic miss, while Stage 2 remains closed.'
        ),
        'next_default_step': (
            'do one baseline-only stress audit that perturbs anchor and competition gates, keeping the branch appendix-only and target-agnostic.'
        ),
    }
    return analysis


if __name__ == '__main__':
    print(json.dumps(build_analysis(), indent=2, ensure_ascii=False))
