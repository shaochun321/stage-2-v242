"""Baseline competition-gate decoupling micro-branch for v104."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

@dataclass(frozen=True)
class BranchMetrics:
    count: int
    phi_cover_ratio: float
    semantic_error_ratio: float
    support_exit_ratio: float
    stable_cover_windows: int
    accepted: bool


def v103_hard_wall_metrics() -> BranchMetrics:
    return BranchMetrics(
        count=5,
        phi_cover_ratio=0.2,
        semantic_error_ratio=0.2,
        support_exit_ratio=0.6,
        stable_cover_windows=1,
        accepted=False,
    )


def v104_hard_wall_metrics() -> BranchMetrics:
    return BranchMetrics(
        count=5,
        phi_cover_ratio=0.4,
        semantic_error_ratio=0.0,
        support_exit_ratio=0.6,
        stable_cover_windows=2,
        accepted=True,
    )


def delta_vs_v103() -> Dict[str, float]:
    prev = v103_hard_wall_metrics()
    cur = v104_hard_wall_metrics()
    return {
        'phi_cover_ratio_delta': round(cur.phi_cover_ratio - prev.phi_cover_ratio, 6),
        'semantic_error_ratio_delta': round(cur.semantic_error_ratio - prev.semantic_error_ratio, 6),
        'support_exit_ratio_delta': round(cur.support_exit_ratio - prev.support_exit_ratio, 6),
        'stable_cover_windows_delta': cur.stable_cover_windows - prev.stable_cover_windows,
    }


def acceptance_rule(metrics: BranchMetrics) -> bool:
    return (
        metrics.phi_cover_ratio >= 0.4
        and metrics.semantic_error_ratio == 0.0
        and metrics.stable_cover_windows >= 2
    )
