from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List


class RegionType(str, Enum):
    SUBSTRATE = "S"
    OBSERVABILITY = "O"
    RELAY = "PHI"
    RESIDUAL = "R"
    BRIDGE = "B"


class MetaCellKind(str, Enum):
    SUBSTRATE = "substrate_cell"
    ANCHOR = "anchor_cell"
    RELAY = "relay_cell"
    RESIDUAL_GATE = "residual_gate_cell"
    BRIDGE = "bridge_cell"


@dataclass
class PhysicalSignal:
    strain: float = 0.0
    interface_flux: float = 0.0
    carrier_density: float = 0.0
    anchor_potential: float = 0.0
    residual_load: float = 0.0
    shell0_bias: float = 0.0

    def add(self, other: "PhysicalSignal") -> "PhysicalSignal":
        return PhysicalSignal(
            strain=self.strain + other.strain,
            interface_flux=self.interface_flux + other.interface_flux,
            carrier_density=self.carrier_density + other.carrier_density,
            anchor_potential=self.anchor_potential + other.anchor_potential,
            residual_load=self.residual_load + other.residual_load,
            shell0_bias=self.shell0_bias + other.shell0_bias,
        )

    def scale(self, factor: float) -> "PhysicalSignal":
        return PhysicalSignal(
            strain=self.strain * factor,
            interface_flux=self.interface_flux * factor,
            carrier_density=self.carrier_density * factor,
            anchor_potential=self.anchor_potential * factor,
            residual_load=self.residual_load * factor,
            shell0_bias=self.shell0_bias * factor,
        )


@dataclass
class LedgerEvent:
    key: str
    region: RegionType
    severity: str
    trigger: str
    details: Dict[str, float] = field(default_factory=dict)


@dataclass
class LineageInfo:
    stage1_role: str
    stage1_modules: List[str] = field(default_factory=list)
    stage1_concepts: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    note: str = ""


@dataclass
class MetaCellState:
    name: str
    kind: MetaCellKind
    region: RegionType
    signal: PhysicalSignal = field(default_factory=PhysicalSignal)
    memory: float = 0.0
    threshold: float = 0.2
    connections: List[str] = field(default_factory=list)
    lineage: LineageInfo = field(
        default_factory=lambda: LineageInfo(stage1_role="unassigned")
    )
