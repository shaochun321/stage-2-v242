from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List
import json

BASE = Path(__file__).resolve().parent
V101_PATH = BASE / 'stage1_baseline_only_bounded_runtime_adjustment_emulator_v101_analysis.json'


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

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class StressScenario:
    scenario_id: str
    scenario_kind: str
    anchor_shift: float
    competition_shift: float
    temporal_shift: float
    support_shift: float
    semantic_shift: float

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


BASE_EVENTS = [
    RuntimeEvent('C0', 'baseline_cover_seed', 0.72, 0.52, 0.72, 0.68, 0.08),
    RuntimeEvent('C1', 'baseline_cover_alignment', 0.76, 0.60, 0.80, 0.76, 0.05),
    RuntimeEvent('C2', 'baseline_cover_hold_1', 0.74, 0.64, 0.82, 0.78, 0.03),
    RuntimeEvent('C3', 'baseline_cover_hold_2', 0.62, 0.62, 0.76, 0.74, 0.03),
    RuntimeEvent('C4', 'baseline_cover_tail', 0.34, 0.55, 0.64, 0.58, 0.05),
]

SCENARIOS = [
    StressScenario('S0', 'reference_replay', 0.00, 0.00, 0.00, 0.00, 0.00),
    StressScenario('S1', 'mild_anchor_drag', -0.03, 0.00, 0.00, 0.00, 0.00),
    StressScenario('S2', 'mild_competition_spike', 0.00, 0.04, 0.00, 0.00, 0.00),
    StressScenario('S3', 'temporal_friction', 0.00, 0.00, -0.03, -0.01, 0.00),
    StressScenario('S4', 'balanced_mild_pressure', -0.02, 0.03, -0.02, -0.01, 0.00),
    StressScenario('S5', 'hard_competition_wall', -0.08, 0.16, -0.05, -0.05, -0.05),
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


def _outcome(support: float, semantic: float, anchor: float, competition: float) -> str:
    if support >= 0.56 and semantic >= 0.58 and anchor >= 0.60:
        return 'phi_cover'
    if support >= 0.44 and (semantic < 0.54 or competition >= 0.30):
        return 'semantic_miss'
    return 'support_exit'


def _ratio(windows: List[RuntimeWindow], outcome: str) -> float:
    if not windows:
        return 0.0
    return round(sum(1 for w in windows if w.outcome == outcome) / float(len(windows)), 6)


def _stable_cover_windows(windows: List[RuntimeWindow]) -> int:
    best = 0
    cur = 0
    for w in windows:
        if w.outcome == 'phi_cover':
            cur += 1
            best = max(best, cur)
        else:
            cur = 0
    return best


def run_scenario(scenario: StressScenario) -> Dict[str, Any]:
    support = semantic = temporal = anchor = competition = 0.0
    windows: List[RuntimeWindow] = []
    for event in BASE_EVENTS:
        e_support = clamp01(event.support_impulse + scenario.support_shift)
        e_semantic = clamp01(event.semantic_impulse + scenario.semantic_shift)
        e_temporal = clamp01(event.temporal_impulse + scenario.temporal_shift)
        e_anchor = clamp01(event.anchor_impulse + scenario.anchor_shift)
        e_ambiguity = clamp01(event.ambiguity_impulse + scenario.competition_shift)

        support = clamp01(0.18 * support + 0.50 * e_support + 0.20 * temporal + 0.12 * anchor)
        semantic = clamp01(0.20 * semantic + 0.80 * e_semantic)
        temporal = clamp01(0.18 * temporal + 0.82 * e_temporal)
        anchor = clamp01(0.18 * anchor + 0.35 * e_anchor + 0.47 * temporal)
        competition = clamp01(0.26 * competition + e_ambiguity + max(0.0, support - semantic) * 0.10)
        support = clamp01(support - 0.05 * competition)
        outcome = _outcome(support, semantic, anchor, competition)
        windows.append(RuntimeWindow(event.step_id, event.event_kind, support, semantic, temporal, anchor, competition, outcome))

    summary = {
        'phi_cover_ratio': _ratio(windows, 'phi_cover'),
        'semantic_error_ratio': _ratio(windows, 'semantic_miss'),
        'support_exit_ratio': _ratio(windows, 'support_exit'),
        'stable_cover_windows': _stable_cover_windows(windows),
        'accepted': (
            _stable_cover_windows(windows) >= 2
            and _ratio(windows, 'semantic_miss') == 0.0
            and _ratio(windows, 'phi_cover') >= 0.4
            and _ratio(windows, 'support_exit') <= 0.6
        ),
    }
    return {
        'scenario': scenario.to_dict(),
        'windows': [w.to_dict() for w in windows],
        'summary': summary,
    }


def build_analysis() -> Dict[str, Any]:
    v101 = json.loads(V101_PATH.read_text(encoding='utf-8'))
    v101_branch = v101['baseline_only_runtime_adjustment']
    scenario_runs = [run_scenario(s) for s in SCENARIOS]

    mild = [r for r in scenario_runs if r['scenario']['scenario_id'] in {'S0', 'S1', 'S2', 'S3', 'S4'}]
    hard = [r for r in scenario_runs if r['scenario']['scenario_id'] == 'S5'][0]

    mild_accept_count = sum(1 for r in mild if r['summary']['accepted'])
    mild_mean_phi = round(sum(r['summary']['phi_cover_ratio'] for r in mild) / len(mild), 6)
    mild_mean_support_exit = round(sum(r['summary']['support_exit_ratio'] for r in mild) / len(mild), 6)
    mild_min_stable_windows = min(r['summary']['stable_cover_windows'] for r in mild)
    any_semantic_miss_in_mild = any(r['summary']['semantic_error_ratio'] > 0.0 for r in mild)

    overall = {
        'mild_accept_count': mild_accept_count,
        'mild_scenario_count': len(mild),
        'mild_mean_phi_cover_ratio': mild_mean_phi,
        'mild_mean_support_exit_ratio': mild_mean_support_exit,
        'mild_min_stable_cover_windows': mild_min_stable_windows,
        'any_semantic_miss_in_mild': any_semantic_miss_in_mild,
        'hard_wall_phi_cover_ratio': hard['summary']['phi_cover_ratio'],
        'hard_wall_support_exit_ratio': hard['summary']['support_exit_ratio'],
        'hard_wall_stable_cover_windows': hard['summary']['stable_cover_windows'],
        'hard_wall_accepted': hard['summary']['accepted'],
        'window_consolidation_status': 'real_but_fragile',
    }

    accepted = (
        mild_accept_count == len(mild)
        and not any_semantic_miss_in_mild
        and mild_min_stable_windows >= 2
        and not hard['summary']['accepted']
    )

    return {
        'protocol': 'stage1_baseline_window_consolidation_stress_audit_v102',
        'status': 'appendix_only_runtime_continuation',
        'lineage': {
            'authoritative_mainline': 'v62 raw/process-only candidate',
            'direct_parent': 'v101 baseline-only bounded runtime adjustment emulator',
            'stage2_status': 'closed',
        },
        'reference_v101_baseline_branch': {
            'phi_cover_ratio': v101_branch['branch_run']['summary']['phi_cover_ratio'],
            'semantic_error_ratio': v101_branch['branch_run']['summary']['semantic_error_ratio'],
            'support_exit_ratio': v101_branch['branch_run']['summary']['support_exit_ratio'],
            'stable_cover_windows': v101_branch['delta_vs_v100_baseline_branch']['stable_cover_windows'],
            'accepted': v101_branch['acceptance']['accepted'],
        },
        'stress_scenarios': scenario_runs,
        'stress_audit_summary': overall,
        'acceptance': {
            'accepted': accepted,
            'reasons': [
                'all_mild_scenarios_hold_two_window_cover',
                'no_semantic_miss_in_mild',
                'hard_wall_still_breaks_consolidation',
            ],
        },
        'why_this_status_happened': {
            'cold_reading': 'the baseline windows became real enough to survive mild anchor and competition stress, but they still fail under a hard competition wall because the semantic core is only partly consolidated.',
            'root_cause_tags': [
                'baseline_semantic_core_cover',
                'support_exit_tail_persists',
                'window_consolidation_real_but_fragile',
                'competition_wall_breaks_cover_before_semantic_miss_reappears',
            ],
        },
        'self_supervision_boundary': {
            'allowed_internal_losses': ALLOWED_INTERNAL_LOSSES,
            'forbidden_internal_losses': FORBIDDEN_INTERNAL_LOSSES,
            'claim_boundary': 'no external seeing claim; no target-aware rescue; ledger-facing internal adjustments only',
        },
        'authoritative_reading': (
            'v102 shows the v101 baseline cover region is not a one-off coincidence: it survives a bounded set of mild anchor and competition stresses without semantic miss, '
            'but still breaks under a hard competition wall, so the consolidation is real yet still fragile.'
        ),
        'next_default_step': (
            'keep Stage 2 closed and do one baseline-only semantic separator tightening branch instead of broadening back to multi-object runtime work.'
        ),
    }


if __name__ == '__main__':
    print(json.dumps(build_analysis(), indent=2, ensure_ascii=False))
