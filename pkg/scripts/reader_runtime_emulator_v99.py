from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import reader_probe_snapshots_v98 as v98  # type: ignore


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


BASELINE_LOCAL_EVENTS = [
    RuntimeEvent('B0', 'baseline_transition_burst', 0.74, 0.22, 0.66, 0.63, ambiguity_impulse=0.18),
    RuntimeEvent('B1', 'baseline_transition_burst', 0.71, 0.24, 0.64, 0.61, ambiguity_impulse=0.16),
    RuntimeEvent('B2', 'baseline_transition_burst', 0.69, 0.27, 0.62, 0.60, ambiguity_impulse=0.13),
    RuntimeEvent('B3', 'baseline_transition_tail', 0.18, 0.43, 0.40, 0.30, ambiguity_impulse=0.08),
]

BASELINE_FULL_EVENTS = [
    RuntimeEvent('B0', 'baseline_full_branch_entry', 0.66, 0.31, 0.66, 0.59, ambiguity_impulse=0.15),
    RuntimeEvent('B1', 'baseline_support_conversion', 0.31, 0.39, 0.71, 0.44, ambiguity_impulse=0.09),
    RuntimeEvent('B2', 'baseline_support_conversion', 0.25, 0.43, 0.74, 0.38, ambiguity_impulse=0.07),
    RuntimeEvent('B3', 'baseline_support_conversion', 0.22, 0.47, 0.71, 0.34, ambiguity_impulse=0.06),
]

ROTATION_LOCAL_EVENTS = [
    RuntimeEvent('R0', 'rotation_local_burst', 0.20, 0.76, 0.45, 0.38, fatigue_impulse=0.08),
    RuntimeEvent('R1', 'rotation_local_burst', 0.22, 0.78, 0.49, 0.41, fatigue_impulse=0.09),
    RuntimeEvent('R2', 'rotation_local_burst', 0.24, 0.80, 0.53, 0.44, fatigue_impulse=0.10),
    RuntimeEvent('R3', 'rotation_local_tail', 0.26, 0.82, 0.50, 0.42, fatigue_impulse=0.11),
]

ROTATION_FULL_EVENTS = [
    RuntimeEvent('R0', 'rotation_recurrent_warmup', 0.28, 0.79, 0.72, 0.50, fatigue_impulse=0.05),
    RuntimeEvent('R1', 'rotation_recurrent_alignment', 0.70, 0.84, 0.84, 0.74, fatigue_impulse=0.04),
    RuntimeEvent('R2', 'rotation_recurrent_decay', 0.29, 0.80, 0.63, 0.48, fatigue_impulse=0.08),
    RuntimeEvent('R3', 'rotation_recurrent_decay', 0.24, 0.78, 0.57, 0.44, fatigue_impulse=0.10),
]


def baseline_events(branch: str) -> List[RuntimeEvent]:
    if branch == 'local_only':
        return list(BASELINE_LOCAL_EVENTS)
    if branch == 'full_branch':
        return list(BASELINE_FULL_EVENTS)
    raise ValueError(f'unknown baseline branch: {branch}')


def rotation_events(branch: str) -> List[RuntimeEvent]:
    if branch == 'local_only':
        return list(ROTATION_LOCAL_EVENTS)
    if branch == 'full_branch':
        return list(ROTATION_FULL_EVENTS)
    raise ValueError(f'unknown rotation branch: {branch}')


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



def run_baseline_branch(branch: str) -> RuntimeRun:
    events = baseline_events(branch)
    support = 0.0
    semantic = 0.0
    temporal = 0.0
    anchor = 0.0
    competition = 0.0
    windows: List[RuntimeWindow] = []
    for event in events:
        prev_support = support
        prev_temporal = temporal
        support = clamp01(0.25 * support + 0.75 * event.support_impulse)
        semantic = clamp01(0.20 * semantic + 0.80 * event.semantic_impulse)
        temporal = clamp01(0.25 * temporal + 0.75 * event.temporal_impulse)
        anchor = clamp01(0.30 * anchor + 0.45 * event.anchor_impulse + 0.25 * temporal)
        competition = clamp01(0.35 * competition + event.ambiguity_impulse + max(0.0, support - semantic) * 0.20)
        if branch == 'full_branch':
            support = clamp01(support - 0.12 * competition)
            anchor = clamp01(anchor - 0.05 * competition)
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
        branch=branch,
        windows=windows,
        summary=summary,
    )



def _rotation_outcome(support: float, anchor: float, temporal: float) -> str:
    if support >= 0.56 and anchor >= 0.56 and temporal >= 0.60:
        return 'phi_cover'
    return 'support_exit'



def run_rotation_branch(branch: str) -> RuntimeRun:
    events = rotation_events(branch)
    support = 0.0
    semantic = 0.70
    temporal = 0.0
    anchor = 0.0
    recurrent = 0.0
    fatigue = 0.0
    windows: List[RuntimeWindow] = []
    for event in events:
        prev_temporal = temporal
        recurrent = clamp01(0.50 * recurrent + 0.50 * event.temporal_impulse)
        fatigue = clamp01(0.45 * fatigue + event.fatigue_impulse)
        support = clamp01(0.20 * support + 0.55 * event.support_impulse + 0.25 * recurrent - 0.10 * fatigue)
        temporal = clamp01(0.25 * temporal + 0.75 * event.temporal_impulse)
        anchor = clamp01(0.25 * anchor + 0.35 * event.anchor_impulse + 0.40 * temporal)
        semantic = clamp01(0.60 * semantic + 0.40 * event.semantic_impulse)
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
        branch=branch,
        windows=windows,
        summary=summary,
    )



def build_runtime_comparison() -> Dict[str, Any]:
    base_local = run_baseline_branch('local_only')
    base_full = run_baseline_branch('full_branch')
    rot_local = run_rotation_branch('local_only')
    rot_full = run_rotation_branch('full_branch')

    baseline_delta = {
        'phi_cover_gain': round(float(base_full.summary['phi_cover_ratio']) - float(base_local.summary['phi_cover_ratio']), 6),
        'semantic_error_change': round(float(base_full.summary['semantic_error_ratio']) - float(base_local.summary['semantic_error_ratio']), 6),
        'support_exit_change': round(float(base_full.summary['support_exit_ratio']) - float(base_local.summary['support_exit_ratio']), 6),
        'semantic_rescue_mass': round(float(base_local.summary['semantic_error_ratio']) - float(base_full.summary['semantic_error_ratio']), 6),
        'support_conversion_mass': round(float(base_full.summary['support_exit_ratio']) - float(base_local.summary['support_exit_ratio']), 6),
    }
    baseline_delta['conversion_ratio'] = round(
        baseline_delta['support_conversion_mass'] / baseline_delta['semantic_rescue_mass'], 6
    ) if baseline_delta['semantic_rescue_mass'] > 0.0 else 0.0

    rotation_delta = {
        'phi_cover_gain': round(float(rot_full.summary['phi_cover_ratio']) - float(rot_local.summary['phi_cover_ratio']), 6),
        'support_exit_reduction': round(float(rot_local.summary['support_exit_ratio']) - float(rot_full.summary['support_exit_ratio']), 6),
        'new_semantic_miss_ratio': round(float(rot_full.summary['semantic_error_ratio']) - float(rot_local.summary['semantic_error_ratio']), 6),
    }

    baseline_acceptance = {
        'accepted': bool(baseline_delta['phi_cover_gain'] > 0.0 and baseline_delta['conversion_ratio'] < 0.5),
        'reasons': [
            reason
            for reason, cond in [
                ('phi_cover_zero', float(base_full.summary['phi_cover_ratio']) <= 0.0),
                ('conversion_without_repair', baseline_delta['conversion_ratio'] >= 0.5),
            ]
            if cond
        ],
    }
    rotation_acceptance = {
        'accepted': bool(rotation_delta['phi_cover_gain'] > 0.25 and rotation_delta['support_exit_reduction'] > 0.25 and rotation_delta['new_semantic_miss_ratio'] <= 0.0),
        'reasons': [
            reason
            for reason, cond in [
                ('at_partial_rescue_boundary', rotation_delta['phi_cover_gain'] <= 0.25),
                ('support_continuity_not_beyond_current_boundary', rotation_delta['support_exit_reduction'] <= 0.25),
                ('new_semantic_miss_introduced', rotation_delta['new_semantic_miss_ratio'] > 0.0),
            ]
            if cond
        ],
    }

    return {
        'baseline_semantic_core_probe': {
            'local_only': base_local.to_dict(),
            'full_branch': base_full.to_dict(),
            'delta': baseline_delta,
            'acceptance': baseline_acceptance,
            'reading': 'runtime emulation reproduces semantic rescue turning into support conversion without any positive phi-cover window',
        },
        'rotation_support_continuity_probe': {
            'local_only': rot_local.to_dict(),
            'full_branch': rot_full.to_dict(),
            'delta': rotation_delta,
            'acceptance': rotation_acceptance,
            'reading': 'runtime emulation reproduces one real cover window, but only at the strict +0.25 / -0.25 boundary',
        },
    }



def build_self_supervision_boundary() -> Dict[str, Any]:
    plan = v98.v97.build_default_plan()
    return {
        'allowed_internal_losses': plan.allowed_internal_losses,
        'forbidden_internal_losses': plan.forbidden_internal_losses,
        'rule': 'self-supervision may act only on internal ledger variables and may not enter as target labels, external evaluator reward or opaque rescue objective',
        'storage_rule': 'non-intuitive R_k / Phi_k stay as structured tuples, traces and anchor-linked records',
        'claim_boundary': 'no external seeing claim until an L4 external consequence record exists',
    }



def build_trace_examples() -> Dict[str, Any]:
    comparison = build_runtime_comparison()
    return {
        'baseline_semantic_core_probe': comparison['baseline_semantic_core_probe']['full_branch']['windows'],
        'rotation_support_continuity_probe': comparison['rotation_support_continuity_probe']['full_branch']['windows'],
    }



def build_event_stream_examples() -> Dict[str, Any]:
    return {
        'baseline_semantic_core_probe': {
            'local_only': [event.to_dict() for event in baseline_events('local_only')],
            'full_branch': [event.to_dict() for event in baseline_events('full_branch')],
        },
        'rotation_support_continuity_probe': {
            'local_only': [event.to_dict() for event in rotation_events('local_only')],
            'full_branch': [event.to_dict() for event in rotation_events('full_branch')],
        },
    }


def build_analysis() -> Dict[str, Any]:
    comparison = build_runtime_comparison()
    baseline = comparison['baseline_semantic_core_probe']
    rotation = comparison['rotation_support_continuity_probe']
    return {
        'protocol': 'stage1_bounded_reader_runtime_emulator_v99',
        'status': 'appendix_only_bounded_runtime_emulator_continuation',
        'lineage': {
            'mainline_reference': 'v62 raw/process-only candidate',
            'direct_parent': 'v98 minimal reader probe snapshots',
            'stage2_status': 'closed',
            'bundle_type': 'workspace_style_bounded_runtime_emulator_continuation',
        },
        'runtime_emulator': comparison,
        'self_supervision_boundary': build_self_supervision_boundary(),
        'carried_forward_cold_reading': {
            'baseline_shell': 'semantic core remains mandatory because runtime still cannot create positive cover',
            'rotation_z_pos_early_soft': 'support continuity remains mandatory because runtime still only reaches the strict partial-rescue boundary',
        },
        'authoritative_reading': 'v99 turns the two probes into bounded runtime emulators: baseline still shows conversion_without_cover_repair, while rotation early-soft still reaches only the strict partial-rescue boundary. Internal self-supervision is allowed only as ledger-facing consistency pressure, not as external reward or target-aware rescue.',
        'next_default_step': 'build two narrow runtime-adjustment branches that try to lift baseline phi-cover above zero and push rotation support continuity beyond the current +0.25 / -0.25 boundary without opening Stage 2',
    }


if __name__ == '__main__':
    import json
    print(json.dumps(build_analysis(), indent=2, ensure_ascii=False))
