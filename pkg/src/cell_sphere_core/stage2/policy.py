from __future__ import annotations

from typing import Any, Dict

from .types import LedgerEvent, MetaCellState, RegionType

DEFAULT_POLICY_CONFIG: Dict[str, Any] = {
    "shell0_bias_threshold": 0.25,
    "residual_load_threshold": None,
    "severity": "B1_audit_boundary",
    "trigger": "shell0_bias_or_residual_threshold",
    "placeholder_key": "translation_x_neg_shell0_selective_depletion_placeholder",
}


class PlaceholderPolicy:
    def __init__(self, config: Dict[str, Any] | None = None) -> None:
        merged = dict(DEFAULT_POLICY_CONFIG)
        if config:
            merged.update(config)
        self.config = merged

    def maybe_emit_placeholder_event(self, cell: MetaCellState) -> LedgerEvent | None:
        signal = cell.signal
        if cell.region is not RegionType.RESIDUAL:
            return None
        shell0_threshold = float(self.config["shell0_bias_threshold"])
        residual_threshold_raw = self.config.get("residual_load_threshold")
        residual_threshold = cell.threshold if residual_threshold_raw is None else float(residual_threshold_raw)
        if signal.shell0_bias < shell0_threshold and signal.residual_load < residual_threshold:
            return None
        return LedgerEvent(
            key=str(self.config["placeholder_key"]),
            region=cell.region,
            severity=str(self.config["severity"]),
            trigger=str(self.config["trigger"]),
            details={
                "shell0_bias": round(signal.shell0_bias, 6),
                "residual_load": round(signal.residual_load, 6),
                "anchor_potential": round(signal.anchor_potential, 6),
                "carrier_density": round(signal.carrier_density, 6),
            },
        )
