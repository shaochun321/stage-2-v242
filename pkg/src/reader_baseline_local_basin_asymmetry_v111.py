from dataclasses import dataclass

@dataclass(frozen=True)
class BasinPoint:
    competition_shift: float
    phi_cover_ratio: float
    semantic_error_ratio: float
    support_exit_ratio: float
    stable_cover_windows: int
    normalized_depth_score: float = 0.0

def pair_asymmetry(left: BasinPoint, right: BasinPoint):
    return {
        "phi_cover_abs_diff": round(abs(left.phi_cover_ratio-right.phi_cover_ratio),4),
        "semantic_error_abs_diff": round(abs(left.semantic_error_ratio-right.semantic_error_ratio),4),
        "support_exit_abs_diff": round(abs(left.support_exit_ratio-right.support_exit_ratio),4),
        "stable_windows_abs_diff": abs(left.stable_cover_windows-right.stable_cover_windows),
        "depth_score_abs_diff": round(abs(left.normalized_depth_score-right.normalized_depth_score),4),
    }
