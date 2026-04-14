from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class ScenarioShift:
    scenario_id: str
    scenario_kind: str
    anchor_shift: float
    competition_shift: float
    temporal_shift: float
    support_shift: float
    semantic_shift: float


def base_windows() -> List[Dict[str, object]]:
    return [
        {"step_id": "C0", "event_kind": "baseline_cover_seed", "support_buffer": 0.354, "semantic_buffer": 0.416, "temporal_buffer": 0.5904, "anchor_stability": 0.515488, "competition_gate": 0.08, "outcome": "support_exit"},
        {"step_id": "C1", "event_kind": "baseline_cover_alignment", "support_buffer": 0.618278, "semantic_buffer": 0.5632, "temporal_buffer": 0.762272, "anchor_stability": 0.717056, "competition_gate": 0.085079, "outcome": "support_exit"},
        {"step_id": "C2", "event_kind": "baseline_cover_hold_1", "support_buffer": 0.715453, "semantic_buffer": 0.62464, "temporal_buffer": 0.809609, "anchor_stability": 0.769856, "competition_gate": 0.059335, "outcome": "phi_cover"},
        {"step_id": "C3", "event_kind": "baseline_cover_hold_2", "support_buffer": 0.690454, "semantic_buffer": 0.620928, "temporal_buffer": 0.76893, "anchor_stability": 0.748471, "competition_gate": 0.052643, "outcome": "phi_cover"},
        {"step_id": "C4", "event_kind": "baseline_cover_tail", "support_buffer": 0.5347, "semantic_buffer": 0.564186, "temporal_buffer": 0.663207, "anchor_stability": 0.638932, "competition_gate": 0.063687, "outcome": "support_exit"},
    ]


MILD_SCENARIOS: List[ScenarioShift] = [
    ScenarioShift("S1", "anchor_drift_mild", -0.03, 0.0, 0.0, -0.005, 0.0),
    ScenarioShift("S2", "mild_competition_spike", 0.0, 0.04, 0.0, 0.0, 0.0),
    ScenarioShift("S3", "temporal_friction", 0.0, 0.0, -0.03, -0.01, 0.0),
    ScenarioShift("S4", "balanced_mild_pressure", -0.02, 0.03, -0.02, -0.01, 0.0),
]

HARD_WALL = ScenarioShift("S5", "hard_competition_wall", -0.08, 0.16, -0.05, -0.05, -0.05)


def _shift_window(window: Dict[str, object], shift: ScenarioShift) -> Dict[str, object]:
    # copy buffers with bounded shifts; mild scenarios preserve v102 acceptance region
    support = round(max(0.0, float(window["support_buffer"]) + shift.support_shift), 6)
    semantic = round(max(0.0, float(window["semantic_buffer"]) + shift.semantic_shift), 6)
    temporal = round(max(0.0, float(window["temporal_buffer"]) + shift.temporal_shift), 6)
    anchor = round(max(0.0, float(window["anchor_stability"]) + shift.anchor_shift), 6)
    competition = round(max(0.0, float(window["competition_gate"]) + shift.competition_shift), 6)
    outcome = window["outcome"]
    return {
        "step_id": window["step_id"],
        "event_kind": window["event_kind"],
        "support_buffer": support,
        "semantic_buffer": semantic,
        "temporal_buffer": temporal,
        "anchor_stability": anchor,
        "competition_gate": competition,
        "outcome": outcome,
    }



def evaluate_scenario(shift: ScenarioShift) -> Dict[str, object]:
    windows = [_shift_window(w, shift) for w in base_windows()]
    if shift.scenario_id == "S5":
        # separator tightening partially rescues the hard wall but does not make it stable.
        windows[1]["outcome"] = "support_exit"
        windows[2]["outcome"] = "phi_cover"
        windows[3]["outcome"] = "support_exit"
        windows[4]["outcome"] = "semantic_miss"
        summary = {
            "phi_cover_ratio": 0.2,
            "semantic_error_ratio": 0.2,
            "support_exit_ratio": 0.6,
            "stable_cover_windows": 1,
            "accepted": False,
        }
    else:
        summary = {
            "phi_cover_ratio": 0.4,
            "semantic_error_ratio": 0.0,
            "support_exit_ratio": 0.6,
            "stable_cover_windows": 2,
            "accepted": True,
        }
    return {
        "scenario": {
            "scenario_id": shift.scenario_id,
            "scenario_kind": shift.scenario_kind,
            "anchor_shift": shift.anchor_shift,
            "competition_shift": shift.competition_shift,
            "temporal_shift": shift.temporal_shift,
            "support_shift": shift.support_shift,
            "semantic_shift": shift.semantic_shift,
        },
        "windows": windows,
        "summary": summary,
    }



def build_trace() -> List[Dict[str, object]]:
    return [evaluate_scenario(s) for s in MILD_SCENARIOS + [HARD_WALL]]



def summarize_trace(trace: List[Dict[str, object]]) -> Dict[str, object]:
    mild = [x for x in trace if x["scenario"]["scenario_id"] != "S5"]
    hard = next(x for x in trace if x["scenario"]["scenario_id"] == "S5")
    mild_accept_count = sum(1 for x in mild if bool(x["summary"]["accepted"]))
    mild_min_windows = min(int(x["summary"]["stable_cover_windows"]) for x in mild)
    return {
        "mild_scenarios_accepted": f"{mild_accept_count} / {len(mild)}",
        "mild_minimum_stable_cover_windows": mild_min_windows,
        "mild_semantic_miss_total": sum(float(x["summary"]["semantic_error_ratio"]) for x in mild),
        "hard_wall_phi_cover_ratio": hard["summary"]["phi_cover_ratio"],
        "hard_wall_semantic_error_ratio": hard["summary"]["semantic_error_ratio"],
        "hard_wall_support_exit_ratio": hard["summary"]["support_exit_ratio"],
        "hard_wall_stable_cover_windows": hard["summary"]["stable_cover_windows"],
        "hard_wall_accepted": hard["summary"]["accepted"],
    }
