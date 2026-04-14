from __future__ import annotations

from dataclasses import replace

from .types import MetaCellKind, MetaCellState, PhysicalSignal


class BaseMetaCell:
    def __init__(self, state: MetaCellState) -> None:
        self.state = state

    def step(self, incoming: PhysicalSignal) -> MetaCellState:
        raise NotImplementedError


class SubstrateCell(BaseMetaCell):
    def step(self, incoming: PhysicalSignal) -> MetaCellState:
        mixed = self.state.signal.add(incoming.scale(0.6))
        mixed.strain *= 0.9
        mixed.interface_flux += 0.2 * mixed.strain
        mixed.carrier_density += 0.1 * mixed.interface_flux
        self.state = replace(self.state, signal=mixed, memory=0.85 * self.state.memory + 0.15 * mixed.strain)
        return self.state


class AnchorCell(BaseMetaCell):
    def step(self, incoming: PhysicalSignal) -> MetaCellState:
        mixed = self.state.signal.add(incoming.scale(0.5))
        mixed.anchor_potential = 0.7 * self.state.signal.anchor_potential + 0.3 * (
            mixed.interface_flux + mixed.carrier_density
        )
        mixed.shell0_bias = 0.8 * mixed.shell0_bias + 0.2 * incoming.shell0_bias
        self.state = replace(self.state, signal=mixed, memory=0.9 * self.state.memory + 0.1 * mixed.anchor_potential)
        return self.state


class RelayCell(BaseMetaCell):
    def step(self, incoming: PhysicalSignal) -> MetaCellState:
        mixed = self.state.signal.add(incoming.scale(0.75))
        mixed.interface_flux = 0.5 * mixed.interface_flux + 0.5 * mixed.anchor_potential
        mixed.carrier_density = 0.6 * mixed.carrier_density + 0.4 * mixed.interface_flux
        self.state = replace(self.state, signal=mixed, memory=0.8 * self.state.memory + 0.2 * mixed.carrier_density)
        return self.state


class ResidualGateCell(BaseMetaCell):
    def step(self, incoming: PhysicalSignal) -> MetaCellState:
        mixed = self.state.signal.add(incoming.scale(0.65))
        mismatch = abs(mixed.anchor_potential - mixed.carrier_density) + max(0.0, mixed.shell0_bias)
        mixed.residual_load = 0.6 * self.state.signal.residual_load + 0.4 * mismatch
        self.state = replace(self.state, signal=mixed, memory=0.9 * self.state.memory + 0.1 * mixed.residual_load)
        return self.state


class BridgeCell(BaseMetaCell):
    def step(self, incoming: PhysicalSignal) -> MetaCellState:
        mixed = self.state.signal.add(incoming.scale(0.55))
        mixed.anchor_potential = 0.5 * mixed.anchor_potential + 0.25 * mixed.interface_flux + 0.25 * mixed.residual_load
        self.state = replace(self.state, signal=mixed, memory=0.7 * self.state.memory + 0.3 * mixed.anchor_potential)
        return self.state


def make_metacell(state: MetaCellState) -> BaseMetaCell:
    if state.kind is MetaCellKind.SUBSTRATE:
        return SubstrateCell(state)
    if state.kind is MetaCellKind.ANCHOR:
        return AnchorCell(state)
    if state.kind is MetaCellKind.RELAY:
        return RelayCell(state)
    if state.kind is MetaCellKind.RESIDUAL_GATE:
        return ResidualGateCell(state)
    if state.kind is MetaCellKind.BRIDGE:
        return BridgeCell(state)
    raise ValueError(f"Unsupported meta-cell kind: {state.kind}")
