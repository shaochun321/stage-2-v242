from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from .types import LineageInfo, MetaCellKind, MetaCellState, RegionType

DEFAULT_STAGE2_CONFIG: Dict[str, Any] = {
    "cells": [
        {"name": "s0", "kind": "substrate_cell", "region": "S", "threshold": 0.4, "lineage": {"stage1_role": "cell_sphere_substrate_body", "stage1_modules": ["src/cell_sphere_core/engine/main_loop.py"], "stage1_concepts": ["cell sphere", "foam mesh", "physical substrate"], "tags": ["PHYSICAL-SUBSTRATE", "MAINLINE-CONTINUITY"], "note": "Direct continuation of the Stage-1 physical body rather than a new abstract layer."}},
        {"name": "o0", "kind": "anchor_cell", "region": "O", "threshold": 0.3, "lineage": {"stage1_role": "interface_bundle_observability", "stage1_modules": ["src/cell_sphere_core/analysis/interface_bundles.py", "src/cell_sphere_core/analysis/readout.py"], "stage1_concepts": ["interface bundles", "anchor", "observability"], "tags": ["INTERFACE-BUNDLES", "OBSERVABILITY-ATLAS"], "note": "Expands the Stage-1 interface bundle role into an explicit observability region."}},
        {"name": "p0", "kind": "relay_cell", "region": "PHI", "threshold": 0.3, "lineage": {"stage1_role": "structured_readout_relay", "stage1_modules": ["src/cell_sphere_core/analysis/process_state.py", "src/cell_sphere_core/analysis/process_calculator.py"], "stage1_concepts": ["process state", "low-complexity readout", "Phi_main ancestor"], "tags": ["LOW-COMPLEXITY-READOUT", "PHI-LINEAGE"], "note": "Keeps the Stage-1 relay/readout spirit but does not replace Phi_main by default."}},
        {"name": "r0", "kind": "residual_gate_cell", "region": "R", "threshold": 0.28, "lineage": {"stage1_role": "audit_boundary_router", "stage1_modules": ["src/cell_sphere_core/analysis/mirror_shell_interface.py", "src/cell_sphere_core/analysis/mirror_channel_atlas.py"], "stage1_concepts": ["residual", "divergence", "placeholder ledger"], "tags": ["RESIDUAL-AUDIT", "BOUNDARY-ROUTER"], "note": "Internalizes the audit/boundary role without promoting it to Stage-1 steering logic."}},
        {"name": "b0", "kind": "bridge_cell", "region": "B", "threshold": 0.25, "lineage": {"stage1_role": "cross_layer_bridge", "stage1_modules": ["src/cell_sphere_core/analysis/interface_network.py", "src/cell_sphere_core/analysis/mirror_channel_atlas.py"], "stage1_concepts": ["cross-layer coordination", "channel atlas", "bridge"], "tags": ["MULTI-SHELL-NETWORK", "BRIDGE-LINEAGE"], "note": "Makes Stage-1 bridge-like coordination explicit while keeping intervention-risk visible."}},
    ],
    "couplings": [
        {"source": "s0", "target": "o0", "relation": "substrate_to_anchor", "gain": 0.7},
        {"source": "o0", "target": "p0", "relation": "anchor_to_relay", "gain": 0.8},
        {"source": "p0", "target": "r0", "relation": "relay_to_residual", "gain": 0.6},
        {"source": "r0", "target": "b0", "relation": "residual_to_bridge", "gain": 0.5},
        {"source": "b0", "target": "o0", "relation": "bridge_to_anchor", "gain": 0.3}
    ],
    "feedback": {"substrate_strain": 0.35, "bridge_flux": 0.2, "relay_density": 0.15, "anchor_potential": 0.1, "shell0_bias": 0.1},
    "policy": {"shell0_bias_threshold": 0.25, "residual_load_threshold": None, "severity": "B1_audit_boundary", "trigger": "shell0_bias_or_residual_threshold", "placeholder_key": "translation_x_neg_shell0_selective_depletion_placeholder"},
    "region_lineage": {"S": {"stage1_role": "physical_substrate", "tags": ["PHYSICAL-SUBSTRATE"]}, "O": {"stage1_role": "observability_extension", "tags": ["OBSERVABILITY-ATLAS"]}, "PHI": {"stage1_role": "readout_relay_extension", "tags": ["PHI-LINEAGE"]}, "R": {"stage1_role": "audit_boundary_extension", "tags": ["RESIDUAL-AUDIT"]}, "B": {"stage1_role": "bridge_extension", "tags": ["BRIDGE-LINEAGE"]}}
}

def load_stage2_config(path: str | Path | None = None) -> Dict[str, Any]:
    if path is None:
        return json.loads(json.dumps(DEFAULT_STAGE2_CONFIG))
    return json.loads(Path(path).read_text(encoding="utf-8"))

def _load_lineage(entry: Dict[str, Any]) -> LineageInfo:
    raw = entry.get("lineage") or {}
    return LineageInfo(stage1_role=str(raw.get("stage1_role", "unassigned")), stage1_modules=list(raw.get("stage1_modules", [])), stage1_concepts=list(raw.get("stage1_concepts", [])), tags=list(raw.get("tags", [])), note=str(raw.get("note", "")))

def build_state(entry: Dict[str, Any]) -> MetaCellState:
    return MetaCellState(name=entry["name"], kind=MetaCellKind(entry["kind"]), region=RegionType(entry["region"]), threshold=float(entry.get("threshold", 0.2)), lineage=_load_lineage(entry))
