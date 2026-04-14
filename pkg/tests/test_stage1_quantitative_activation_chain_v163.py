from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.analysis.quantitative_activation import (
    build_quantitative_activation_chain,
    summarize_activation_chains,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "outputs" / "stage1_information_flow_probe_v148" / "stage1_information_flow_probe_v148.json"


def test_activation_chain_builds_for_all_cases() -> None:
    data = json.loads(SOURCE.read_text())
    chains = [build_quantitative_activation_chain(name, payload) for name, payload in data["cases"].items()]
    assert len(chains) == 3
    for chain in chains:
        assert len(chain["packets"]) == 4
        assert chain["summary"]["location_loss_pattern"][0] == "explicit_radial_band"
        assert chain["summary"]["location_loss_pattern"][1] == "compressed_location_not_explicit"


def test_activation_summary_counts_are_consistent() -> None:
    data = json.loads(SOURCE.read_text())
    chains = [build_quantitative_activation_chain(name, payload) for name, payload in data["cases"].items()]
    summary = summarize_activation_chains(chains)
    assert summary["cases_total"] == 3
    assert 0 <= summary["coarse_level_preserved_cases"] <= 3
    assert 0 <= summary["coarse_persistence_preserved_cases"] <= 3


def test_translation_case_keeps_translation_focus_downstream() -> None:
    data = json.loads(SOURCE.read_text())
    chain = build_quantitative_activation_chain("translation_x_neg", data["cases"]["translation_x_neg"])
    packets = {p["stage"]: p for p in chain["packets"]}
    assert packets["process_state"]["focus_bucket"] == "high"
    assert packets["external_readout"]["location_kind"] == "virtual_shell_location"
    assert packets["interface_network"]["location_kind"] == "protocol_layer_location"
