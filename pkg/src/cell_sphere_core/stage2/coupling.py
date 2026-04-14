from __future__ import annotations

from typing import Dict

from .types import MetaCellState, PhysicalSignal

DEFAULT_RELATION_GAIN = {
    "substrate_to_anchor": 0.7,
    "anchor_to_relay": 0.8,
    "relay_to_residual": 0.6,
    "residual_to_bridge": 0.5,
    "bridge_to_anchor": 0.3,
}


def transfer(source: MetaCellState, relation: str, gain: float | None = None) -> PhysicalSignal:
    used_gain = DEFAULT_RELATION_GAIN[relation] if gain is None else gain
    signal = source.signal.scale(used_gain)
    if relation == "relay_to_residual":
        signal.residual_load += 0.2 * abs(source.signal.anchor_potential - source.signal.carrier_density)
    if relation == "bridge_to_anchor":
        signal.anchor_potential *= 0.8
    return signal


def index_couplings(couplings: list[dict]) -> Dict[str, dict]:
    return {f"{c['source']}->{c['target']}": c for c in couplings}
