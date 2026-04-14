from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_stage2_smoke_runs_and_emits_placeholder_for_shell0_case() -> None:
    simulator = Stage2BranchSimulator()
    result = simulator.run(sample_stimuli()["translation_x_neg_shell0_placeholder"], steps=5)
    assert "cells" in result
    assert "ledger_events" in result
    assert result["ledger_events"], "expected placeholder ledger event for shell0 selective depletion case"
    assert result["ledger_events"][0]["key"] == "translation_x_neg_shell0_selective_depletion_placeholder"


def test_stage2_baseline_does_not_emit_placeholder() -> None:
    simulator = Stage2BranchSimulator()
    result = simulator.run(sample_stimuli()["baseline"], steps=4)
    assert result["ledger_events"] == []
