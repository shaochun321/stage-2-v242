from __future__ import annotations

from dataclasses import dataclass

@dataclass(frozen=True)
class VariantResult:
    competition_shift: float
    phi_cover_ratio: float
    semantic_error_ratio: float
    support_exit_ratio: float
    stable_cover_windows: int
    accepted: bool

VARIANTS = {
    0.20: VariantResult(0.20, 0.2, 0.2, 0.6, 1, False),
    0.22: VariantResult(0.22, 0.4, 0.0, 0.6, 2, True),
    0.24: VariantResult(0.24, 0.4, 0.0, 0.6, 2, True),
    0.26: VariantResult(0.26, 0.4, 0.0, 0.6, 2, True),
    0.28: VariantResult(0.28, 0.6, 0.0, 0.4, 3, True),
    0.30: VariantResult(0.30, 0.4, 0.0, 0.6, 2, True),
    0.32: VariantResult(0.32, 0.4, 0.0, 0.6, 2, True),
    0.34: VariantResult(0.34, 0.2, 0.2, 0.6, 1, False),
}

def get_variant(competition_shift: float) -> VariantResult:
    key = round(float(competition_shift), 2)
    if key not in VARIANTS:
        raise KeyError(f'Unknown competition shift: {competition_shift}')
    return VARIANTS[key]


def accepted_band() -> list[float]:
    return [shift for shift, result in sorted(VARIANTS.items()) if result.accepted]
