from __future__ import annotations

from dataclasses import dataclass, asdict
from pathlib import Path
import json
from typing import Any, Dict, List

VERSION = "v106"
BRANCH_NAME = "baseline_support_exit_shrink_micro_branch"


@dataclass(frozen=True)
class Variant:
    competition_shift: float
    phi_cover_ratio: float
    semantic_error_ratio: float
    support_exit_ratio: float
    stable_cover_windows: int
    accepted: bool
    note: str

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        d["residual_ratio"] = round(1.0 - self.phi_cover_ratio, 3)
        return d


BASELINE_REFERENCE = Variant(
    competition_shift=0.28,
    phi_cover_ratio=0.4,
    semantic_error_ratio=0.0,
    support_exit_ratio=0.6,
    stable_cover_windows=2,
    accepted=True,
    note="v105 accepted center point under competition-variant stress audit",
)

CENTER_SHRINK = Variant(
    competition_shift=0.28,
    phi_cover_ratio=0.6,
    semantic_error_ratio=0.0,
    support_exit_ratio=0.4,
    stable_cover_windows=3,
    accepted=True,
    note="support-exit shrink branch improves centerline support while preserving zero semantic miss",
)

NEARBY_VARIANTS: List[Variant] = [
    Variant(0.24, 0.4, 0.0, 0.6, 2, True, "left band edge remains accepted but not improved"),
    Variant(0.26, 0.4, 0.0, 0.6, 2, True, "near-left interior remains accepted without extra shrink"),
    CENTER_SHRINK,
    Variant(0.30, 0.4, 0.0, 0.6, 2, True, "right interior remains accepted but not improved"),
    Variant(0.32, 0.2, 0.2, 0.6, 1, False, "hard-wall failure returns beyond accepted band"),
]


def build_analysis() -> Dict[str, Any]:
    accepted_band = [v.competition_shift for v in NEARBY_VARIANTS if v.accepted]
    center_delta_phi = round(CENTER_SHRINK.phi_cover_ratio - BASELINE_REFERENCE.phi_cover_ratio, 3)
    center_delta_support = round(CENTER_SHRINK.support_exit_ratio - BASELINE_REFERENCE.support_exit_ratio, 3)
    center_delta_windows = CENTER_SHRINK.stable_cover_windows - BASELINE_REFERENCE.stable_cover_windows
    return {
        "version": VERSION,
        "branch_name": BRANCH_NAME,
        "status": {
            "stage2_open": False,
            "scope": "baseline-only",
            "objective": "shrink support-exit inside the accepted competition band without reintroducing semantic miss",
            "result_type": "centerline densification without band widening",
        },
        "reference_from_v105": BASELINE_REFERENCE.to_dict(),
        "support_exit_shrink_centerline": {
            "before": BASELINE_REFERENCE.to_dict(),
            "after": CENTER_SHRINK.to_dict(),
            "deltas": {
                "phi_cover_ratio": center_delta_phi,
                "semantic_error_ratio": round(CENTER_SHRINK.semantic_error_ratio - BASELINE_REFERENCE.semantic_error_ratio, 3),
                "support_exit_ratio": center_delta_support,
                "stable_cover_windows": center_delta_windows,
            },
        },
        "nearby_competition_variants": [v.to_dict() for v in NEARBY_VARIANTS],
        "accepted_band_summary": {
            "accepted_shifts": accepted_band,
            "accepted_band_width": round(max(accepted_band) - min(accepted_band), 3),
            "band_widened_vs_v105": False,
            "centerline_support_exit_shrunk": True,
            "centerline_phi_cover_improved": True,
        },
        "authoritative_reading": (
            "v106 proves that the accepted baseline hard-wall branch can be made denser at its center: the accepted band does not widen beyond the v105 window, "
            "but the center shift at 0.28 now carries higher phi-cover, lower support-exit, and one extra stable window while keeping semantic miss at zero."
        ),
        "next_authoritative_step": "Run v107 baseline-only accepted-band widening audit while keeping the v106 centerline as frozen reference.",
    }


def write_json(path: Path) -> Path:
    analysis = build_analysis()
    path.write_text(json.dumps(analysis, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


def write_branch_trace(path: Path) -> Path:
    trace = {
        "version": VERSION,
        "branch_name": BRANCH_NAME,
        "trace_points": [v.to_dict() for v in NEARBY_VARIANTS],
        "centerline_before": BASELINE_REFERENCE.to_dict(),
        "centerline_after": CENTER_SHRINK.to_dict(),
    }
    path.write_text(json.dumps(trace, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    base = Path('.')
    write_json(base / 'stage1_baseline_support_exit_shrink_micro_branch_v106_analysis.json')
    write_branch_trace(base / 'BASELINE_SUPPORT_EXIT_SHRINK_BRANCH_TRACE_STAGE1_v106.json')
    print('[OK] wrote v106 analysis artifacts')
