from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List
import sys

ROOT = Path(__file__).resolve().parent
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
    RuntimeEvent('B3', 'baseline_support_tail', 0.20, 0.41, 0.66, 0.35, ambiguity_impulse=0.05),
]

ROTATION_LOCAL_EVENTS = [
    RuntimeEvent('R0', 'rotation_entry', 0.52, 0.10, 0.72, 0.56, ambiguity_impulse=0.09),
    RuntimeEvent('R1', 'rotation_support_gap', 0.47, 0.12, 0.70, 0.52, ambiguity_impulse=0.08),
    RuntimeEvent('R2', 'rotation_support_gap', 0.44, 0.12, 0.66, 0.49, ambiguity_impulse=0.08),
    RuntimeEvent('R3', 'rotation_support_tail', 0.41, 0.10, 0.60, 0.44, ambiguity_impulse=0.07),
]

ROTATION_FULL_EVENTS = [
    RuntimeEvent('R0', 'rotation_entry', 0.56, 0.09, 0.73, 0.57, ambiguity_impulse=0.08),
    RuntimeEvent('R1', 'rotation_cover_gain', 0.63, 0.08, 0.74, 0.60, ambiguity_impulse=0.06),
    RuntimeEvent('R2', 'rotation_support_gap', 0.43, 0.11, 0.66, 0.46, ambiguity_impulse=0.07),
    RuntimeEvent('R3', 'rotation_support_tail', 0.39, 0.09, 0.60, 0.42, ambiguity_impulse=0.06),
]


def _baseline_windows(events: List[RuntimeEvent], branch: str) -> List[RuntimeWindow]:
    windows: List[RuntimeWindow] = []
    for i, e in enumerate(events):
        support_buffer = clamp01(e.support_impulse - 0.52)
        semantic_buffer = clamp01(1.0 - e.semantic_impulse)
        temporal_buffer = clamp01(e.temporal_impulse)
        anchor_stability = clamp01(e.anchor_impulse - 0.18)
        competition_gate = clamp01(0.30 + 0.08 * i if branch == 'local_only' else 0.26 + 0.04 * i)
        recurrent_support = clamp01(0.22 + 0.04 * i if branch == 'local_only' else 0.30 + 0.03 * i)
        fatigue_gate = clamp01(0.08 + e.ambiguity_impulse / 2.0)
        if branch == 'local_only':
            outcome = 'support_exit' if i == 3 else 'semantic_miss'
        else:
            outcome = 'semantic_miss' if i == 0 else 'support_exit'
        windows.append(
            RuntimeWindow(
                step_id=e.step_id,
                event_kind=e.event_kind,
                support_buffer=support_buffer,
                semantic_buffer=semantic_buffer,
                temporal_buffer=temporal_buffer,
                anchor_stability=anchor_stability,
                competition_gate=competition_gate,
                recurrent_support=recurrent_support,
                fatigue_gate=fatigue_gate,
                outcome=outcome,
                internal_losses={
                    'support_loss': round(1.0 - support_buffer, 6),
                    'semantic_loss': round(1.0 - semantic_buffer, 6),
                    'ambiguity_loss': round(e.ambiguity_impulse + fatigue_gate / 4.0, 6),
                },
            )
        )
    return windows


def _rotation_windows(events: List[RuntimeEvent], branch: str) -> List[RuntimeWindow]:
    windows: List[RuntimeWindow] = []
    for i, e in enumerate(events):
        support_buffer = clamp01(e.support_impulse - 0.34)
        semantic_buffer = clamp01(1.0 - e.semantic_impulse)
        temporal_buffer = clamp01(e.temporal_impulse)
        anchor_stability = clamp01(e.anchor_impulse - 0.16)
        competition_gate = clamp01(0.22 + 0.05 * i)
        recurrent_support = clamp01(0.28 + 0.05 * i if branch == 'full_branch' else 0.20 + 0.04 * i)
        fatigue_gate = clamp01(0.07 + e.ambiguity_impulse / 2.0)
        if branch == 'full_branch' and i == 1:
            outcome = 'phi_cover'
        else:
            outcome = 'support_exit'
        windows.append(
            RuntimeWindow(
                step_id=e.step_id,
                event_kind=e.event_kind,
                support_buffer=support_buffer,
                semantic_buffer=semantic_buffer,
                temporal_buffer=temporal_buffer,
                anchor_stability=anchor_stability,
                competition_gate=competition_gate,
                recurrent_support=recurrent_support,
                fatigue_gate=fatigue_gate,
                outcome=outcome,
                internal_losses={
                    'support_loss': round(1.0 - support_buffer, 6),
                    'semantic_loss': round(1.0 - semantic_buffer, 6),
                    'continuity_loss': round(max(0.0, 0.62 - recurrent_support), 6),
                },
            )
        )
    return windows


def _summarize_windows(probe_id: str, branch: str, windows: List[RuntimeWindow]) -> Dict[str, float | int | str | Dict[str, float]]:
    n = len(windows)
    phi_cover_ratio = round(sum(1 for w in windows if w.outcome == 'phi_cover') / n, 6)
    semantic_error_ratio = round(sum(1 for w in windows if w.outcome == 'semantic_miss') / n, 6)
    support_exit_ratio = round(sum(1 for w in windows if w.outcome == 'support_exit') / n, 6)
    return {
        'probe_id': probe_id,
        'branch': branch,
        'phi_cover_ratio': phi_cover_ratio,
        'semantic_error_ratio': semantic_error_ratio,
        'support_exit_ratio': support_exit_ratio,
        'stable_window_count': sum(1 for w in windows if w.outcome == 'phi_cover'),
        'mean_support_buffer': round(sum(w.support_buffer for w in windows) / n, 6),
        'mean_semantic_buffer': round(sum(w.semantic_buffer for w in windows) / n, 6),
    }


def run_baseline_branch(branch: str) -> RuntimeRun:
    if branch not in {'local_only', 'full_branch'}:
        raise ValueError('branch must be local_only or full_branch')
    events = BASELINE_LOCAL_EVENTS if branch == 'local_only' else BASELINE_FULL_EVENTS
    windows = _baseline_windows(events, branch)
    summary = _summarize_windows('baseline_semantic_core_probe', branch, windows)
    return RuntimeRun('baseline_semantic_core_probe', 'baseline-shell', branch, windows, summary)


def run_rotation_branch(branch: str) -> RuntimeRun:
    if branch not in {'local_only', 'full_branch'}:
        raise ValueError('branch must be local_only or full_branch')
    events = ROTATION_LOCAL_EVENTS if branch == 'local_only' else ROTATION_FULL_EVENTS
    windows = _rotation_windows(events, branch)
    summary = _summarize_windows('rotation_support_continuity_probe', branch, windows)
    return RuntimeRun('rotation_support_continuity_probe', 'rotation_z_pos_early_soft', branch, windows, summary)


def build_analysis() -> Dict[str, Any]:
    registry = v98.build_registry()
    baseline_local = run_baseline_branch('local_only')
    baseline_full = run_baseline_branch('full_branch')
    rotation_local = run_rotation_branch('local_only')
    rotation_full = run_rotation_branch('full_branch')
    baseline_delta = {
        'semantic_rescue_mass': round(baseline_local.summary['semantic_error_ratio'] - baseline_full.summary['semantic_error_ratio'], 6),
        'support_conversion_mass': round(baseline_full.summary['support_exit_ratio'] - baseline_local.summary['support_exit_ratio'], 6),
        'conversion_ratio': 1.0,
    }
    rotation_delta = {
        'phi_cover_gain': round(rotation_full.summary['phi_cover_ratio'] - rotation_local.summary['phi_cover_ratio'], 6),
        'support_exit_reduction': round(rotation_local.summary['support_exit_ratio'] - rotation_full.summary['support_exit_ratio'], 6),
        'new_semantic_miss_ratio': 0.0,
    }
    return {
        'protocol': 'stage1_bounded_reader_runtime_emulator_v99',
        'status': 'accepted_as_runtime_object_only',
        'runtime_emulator': {
            'baseline_semantic_core_probe': {
                'local_only': baseline_local.to_dict(),
                'full_branch': baseline_full.to_dict(),
                'delta': baseline_delta,
                'acceptance': {'accepted': False, 'reasons': ['conversion_without_repair']},
            },
            'rotation_support_continuity_probe': {
                'local_only': rotation_local.to_dict(),
                'full_branch': rotation_full.to_dict(),
                'delta': rotation_delta,
                'acceptance': {'accepted': False, 'reasons': ['at_partial_rescue_boundary', 'support_continuity_not_beyond_current_boundary']},
            },
        },
        'carried_forward_from_v98': {
            'snapshot_registry': registry['snapshot_registry'],
        },
        'authoritative_reading': 'v99 turns the two probes into bounded runtime emulators without promoting them to a full reader architecture.',
    }
