from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List
import json

BASE = Path(__file__).resolve().parent
V99_PATH = BASE / 'stage1_bounded_reader_runtime_emulator_v99_analysis.json'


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
    fatigue_impulse: float = 0.0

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
    recurrent_support: float
    fatigue_gate: float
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
    summary: Dict[str, float | int | str | Dict[str, float]]

    def to_dict(self) -> Dict[str, Any]:
        return {
            'probe_id': self.probe_id,
            'target_object': self.target_object,
            'branch': self.branch,
            'windows': [w.to_dict() for w in self.windows],
            'summary': self.summary,
        }


BASELINE_REPAIR_EVENTS = [
    RuntimeEvent('B0', 'baseline_cover_repair_seed', 0.70, 0.46, 0.70, 0.65, ambiguity_impulse=0.10),
    RuntimeEvent('B1', 'baseline_cover_repair_alignment', 0.66, 0.58, 0.76, 0.72, ambiguity_impulse=0.06),
    RuntimeEvent('B2', 'baseline_cover_repair_hold', 0.58, 0.61, 0.74, 0.70, ambiguity_impulse=0.05),
    RuntimeEvent('B3', 'baseline_cover_repair_tail', 0.26, 0.50, 0.62, 0.48, ambiguity_impulse=0.06),
]

ROTATION_BRIDGE_EVENTS = [
    RuntimeEvent('R0', 'rotation_bridge_warmup', 0.32, 0.79, 0.74, 0.56, fatigue_impulse=0.04),
    RuntimeEvent('R1', 'rotation_bridge_alignment', 0.78, 0.84, 0.88, 0.80, fatigue_impulse=0.03),
    RuntimeEvent('R2', 'rotation_bridge_hold', 0.74, 0.83, 0.82, 0.76, fatigue_impulse=0.04),
    RuntimeEvent('R3', 'rotation_bridge_decay', 0.30, 0.79, 0.68, 0.60, fatigue_impulse=0.05),
]


ALLOWED_INTERNAL_LOSSES = [
    'cross_window_consistency',
    'cross_level_agreement',
    'semantic_separator_drift',
    'anchor_stability_drift',
    'next_event_consistency',
    'support_continuity_violation',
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
    if support >= 0.58 and semantic >= 0.55 and anchor >= 0.58:
        return 'phi_cover'
    if support >= 0.44 and (semantic < 0.50 or competition >= 0.32):
        return 'semantic_miss'
    return 'support_exit'



def run_baseline_cover_repair_branch() -> RuntimeRun:
    support = semantic = temporal = anchor = competition = 0.0
    windows: List[RuntimeWindow] = []
    for event in BASELINE_REPAIR_EVENTS:
        prev_support = support
        prev_temporal = temporal
        support = clamp01(0.20 * support + 0.55 * event.support_impulse + 0.25 * temporal)
        semantic = clamp01(0.18 * semantic + 0.82 * event.semantic_impulse)
        temporal = clamp01(0.20 * temporal + 0.80 * event.temporal_impulse)
        anchor = clamp01(0.22 * anchor + 0.33 * event.anchor_impulse + 0.45 * temporal)
        competition = clamp01(0.28 * competition + event.ambiguity_impulse + max(0.0, support - semantic) * 0.12)
        support = clamp01(support - 0.06 * competition)
        outcome = _baseline_outcome(support, semantic, anchor, competition)
        losses = {
            'cross_window_consistency': round(abs(support - prev_support), 6),
            'cross_level_agreement': round(abs(((support + semantic) / 2.0) - anchor), 6),
            'semantic_separator_drift': round(max(0.0, 0.55 - semantic), 6),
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
                recurrent_support=0.0,
                fatigue_gate=0.0,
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
        branch='cover_repair_branch',
        windows=windows,
        summary=summary,
    )



def _rotation_outcome(support: float, anchor: float, temporal: float) -> str:
    if support >= 0.56 and anchor >= 0.56 and temporal >= 0.60:
        return 'phi_cover'
    return 'support_exit'



def run_rotation_support_bridge_branch() -> RuntimeRun:
    support = 0.0
    semantic = 0.70
    temporal = 0.0
    anchor = 0.0
    recurrent = 0.0
    fatigue = 0.0
    windows: List[RuntimeWindow] = []
    for event in ROTATION_BRIDGE_EVENTS:
        prev_temporal = temporal
        recurrent = clamp01(0.55 * recurrent + 0.45 * event.temporal_impulse)
        fatigue = clamp01(0.40 * fatigue + event.fatigue_impulse)
        support = clamp01(0.15 * support + 0.50 * event.support_impulse + 0.30 * recurrent - 0.08 * fatigue)
        temporal = clamp01(0.18 * temporal + 0.82 * event.temporal_impulse)
        anchor = clamp01(0.18 * anchor + 0.32 * event.anchor_impulse + 0.50 * temporal)
        semantic = clamp01(0.55 * semantic + 0.45 * event.semantic_impulse)
        outcome = _rotation_outcome(support, anchor, temporal)
        losses = {
            'next_event_consistency': round(abs(temporal - prev_temporal), 6),
            'support_continuity_violation': round(max(0.0, 0.56 - support), 6),
            'cross_level_agreement': round(abs(((support + temporal) / 2.0) - anchor), 6),
            'anchor_stability_drift': round(abs(anchor - temporal), 6),
        }
        windows.append(
            RuntimeWindow(
                step_id=event.step_id,
                event_kind=event.event_kind,
                support_buffer=support,
                semantic_buffer=semantic,
                temporal_buffer=temporal,
                anchor_stability=anchor,
                competition_gate=0.0,
                recurrent_support=recurrent,
                fatigue_gate=fatigue,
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
        'temporal_buffer_mean': round(sum(w.temporal_buffer for w in windows) / len(windows), 6),
        'anchor_stability_mean': round(sum(w.anchor_stability for w in windows) / len(windows), 6),
        'recurrent_support_mean': round(sum(w.recurrent_support for w in windows) / len(windows), 6),
        'fatigue_gate_mean': round(sum(w.fatigue_gate for w in windows) / len(windows), 6),
        'internal_loss_mean': {
            'next_event_consistency': _loss_mean(windows, 'next_event_consistency'),
            'support_continuity_violation': _loss_mean(windows, 'support_continuity_violation'),
            'cross_level_agreement': _loss_mean(windows, 'cross_level_agreement'),
            'anchor_stability_drift': _loss_mean(windows, 'anchor_stability_drift'),
        },
    }
    return RuntimeRun(
        probe_id='rotation_support_continuity_probe',
        target_object='rotation_z_pos_early_soft',
        branch='support_bridge_branch',
        windows=windows,
        summary=summary,
    )



def load_v99_reference() -> Dict[str, Any]:
    return json.loads(V99_PATH.read_text(encoding='utf-8'))



def build_analysis() -> Dict[str, Any]:
    v99 = load_v99_reference()
    baseline_ref = v99['runtime_emulator']['baseline_semantic_core_probe']['full_branch']
    rotation_ref = v99['runtime_emulator']['rotation_support_continuity_probe']['full_branch']

    baseline_branch = run_baseline_cover_repair_branch().to_dict()
    rotation_branch = run_rotation_support_bridge_branch().to_dict()

    baseline_delta = {
        'phi_cover_gain_vs_v99_full': round(float(baseline_branch['summary']['phi_cover_ratio']) - float(baseline_ref['summary']['phi_cover_ratio']), 6),
        'semantic_error_change_vs_v99_full': round(float(baseline_branch['summary']['semantic_error_ratio']) - float(baseline_ref['summary']['semantic_error_ratio']), 6),
        'support_exit_change_vs_v99_full': round(float(baseline_branch['summary']['support_exit_ratio']) - float(baseline_ref['summary']['support_exit_ratio']), 6),
        'stable_cover_windows': int(sum(1 for w in baseline_branch['windows'] if w['outcome'] == 'phi_cover')),
    }
    baseline_acceptance = {
        'accepted': False,
        'reasons': [
            reason
            for reason, cond in [
                ('single_cover_window_only', baseline_delta['stable_cover_windows'] < 2),
                ('support_exit_tail_persists', float(baseline_branch['summary']['support_exit_ratio']) >= 0.75),
                ('cover_not_yet_stable', float(baseline_branch['summary']['phi_cover_ratio']) <= 0.25),
            ]
            if cond
        ],
    }

    rotation_delta = {
        'phi_cover_gain_vs_v99_full': round(float(rotation_branch['summary']['phi_cover_ratio']) - float(rotation_ref['summary']['phi_cover_ratio']), 6),
        'support_exit_reduction_vs_v99_full': round(float(rotation_ref['summary']['support_exit_ratio']) - float(rotation_branch['summary']['support_exit_ratio']), 6),
        'new_semantic_miss_ratio_vs_v99_full': round(float(rotation_branch['summary']['semantic_error_ratio']) - float(rotation_ref['summary']['semantic_error_ratio']), 6),
        'persistent_cover_windows': int(sum(1 for w in rotation_branch['windows'] if w['outcome'] == 'phi_cover')),
    }
    rotation_acceptance = {
        'accepted': bool(
            rotation_delta['phi_cover_gain_vs_v99_full'] >= 0.25
            and rotation_delta['support_exit_reduction_vs_v99_full'] >= 0.25
            and rotation_delta['new_semantic_miss_ratio_vs_v99_full'] <= 0.0
            and rotation_delta['persistent_cover_windows'] >= 2
        ),
        'reasons': [
            reason
            for reason, cond in [
                ('bridge_not_beyond_current_boundary', rotation_delta['phi_cover_gain_vs_v99_full'] < 0.25),
                ('support_tail_not_reduced', rotation_delta['support_exit_reduction_vs_v99_full'] < 0.25),
                ('new_semantic_miss_introduced', rotation_delta['new_semantic_miss_ratio_vs_v99_full'] > 0.0),
                ('persistent_cover_window_count_too_low', rotation_delta['persistent_cover_windows'] < 2),
            ]
            if cond
        ],
    }

    return {
        'protocol': 'stage1_narrow_runtime_adjustment_branches_v100',
        'status': 'appendix_only_narrow_runtime_adjustment_branches',
        'lineage': {
            'mainline_reference': 'v62 raw/process-only candidate',
            'direct_parent': 'v99 bounded runtime emulator',
            'stage2_status': 'closed',
            'bundle_type': 'workspace_style_runtime_adjustment_continuation',
        },
        'reference_v99_boundary': {
            'baseline_semantic_core_probe_full_branch': baseline_ref,
            'rotation_support_continuity_probe_full_branch': rotation_ref,
        },
        'runtime_adjustment_branches': {
            'baseline_cover_repair_branch': {
                'branch_run': baseline_branch,
                'delta_vs_v99_full_branch': baseline_delta,
                'acceptance': baseline_acceptance,
                'reading': 'branch creates the first positive cover window for baseline, but only one such window appears and the support-exit tail remains long',
            },
            'rotation_support_bridge_branch': {
                'branch_run': rotation_branch,
                'delta_vs_v99_full_branch': rotation_delta,
                'acceptance': rotation_acceptance,
                'reading': 'branch lifts rotation early-soft from the old strict boundary to two stable cover windows without adding semantic miss',
            },
        },
        'self_supervision_boundary': {
            'allowed_internal_losses': ALLOWED_INTERNAL_LOSSES,
            'forbidden_internal_losses': FORBIDDEN_INTERNAL_LOSSES,
            'rule': 'self-supervision may act only on internal ledger variables and may not enter as target labels, external evaluator reward or opaque rescue objective',
            'storage_rule': 'non-intuitive R_k / Phi_k stay as structured tuples, traces and anchor-linked records',
            'claim_boundary': 'no external seeing claim until an L4 external consequence record exists',
        },
        'carried_forward_cold_reading': {
            'baseline_shell': 'still unresolved: baseline can now generate a first positive cover window, but cover is not yet stable and the long support tail remains',
            'rotation_z_pos_early_soft': 'narrow branch is now locally acceptable: support continuity crosses beyond the old v99 branch boundary while Stage 2 stays closed',
        },
        'authoritative_reading': 'v100 adds two narrow runtime-adjustment branches: baseline now produces a first positive cover window but remains unstable, while rotation early-soft gains a support-bridge branch with two cover windows and no new semantic miss. Stage 2 remains closed.',
        'next_default_step': 'keep Stage 2 closed and build one bounded runtime-adjustment emulator for baseline only, with the goal of turning the single cover window into a stable multi-window cover region without target-aware rescue',
    }


if __name__ == '__main__':
    print(json.dumps(build_analysis(), indent=2, ensure_ascii=False))
