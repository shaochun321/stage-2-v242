from cell_sphere_core.stage2.config import DEFAULT_STAGE2_CONFIG, build_state
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_build_state_preserves_lineage() -> None:
    state = build_state(DEFAULT_STAGE2_CONFIG["cells"][1])
    assert state.lineage.stage1_role == "interface_bundle_observability"
    assert "INTERFACE-BUNDLES" in state.lineage.tags


def test_simulator_returns_lineage_summary() -> None:
    simulator = Stage2BranchSimulator(config=DEFAULT_STAGE2_CONFIG)
    result = simulator.run(sample_stimuli()["baseline"], steps=2)
    assert result["lineage_summary"]["o0"]["stage1_role"] == "interface_bundle_observability"
    assert "PHYSICAL-SUBSTRATE" in result["lineage_summary"]["s0"]["tags"]
