from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli

CONFIG_DIR = Path("stage2_branch/configs")


def test_default_config_baseline_has_no_placeholder() -> None:
    simulator = Stage2BranchSimulator(config_path=CONFIG_DIR / "stage2_default_config_v146.json")
    result = simulator.run(sample_stimuli()["baseline"], steps=4)
    assert result["ledger_events"] == []


def test_default_config_shell0_case_emits_placeholder() -> None:
    simulator = Stage2BranchSimulator(config_path=CONFIG_DIR / "stage2_default_config_v146.json")
    result = simulator.run(sample_stimuli()["translation_x_neg_shell0_placeholder"], steps=5)
    assert result["ledger_events"]


def test_shell0_focus_config_is_more_sensitive_than_default() -> None:
    default_sim = Stage2BranchSimulator(config_path=CONFIG_DIR / "stage2_default_config_v146.json")
    focus_sim = Stage2BranchSimulator(config_path=CONFIG_DIR / "stage2_shell0_focus_config_v146.json")
    stimulus = sample_stimuli()["translation_x_neg_shell0_placeholder"]
    default_result = default_sim.run(stimulus, steps=5)
    focus_result = focus_sim.run(stimulus, steps=5)
    assert len(focus_result["ledger_events"]) >= len(default_result["ledger_events"])
    assert focus_result["config"]["policy"]["trigger"] == "shell0_focused_threshold"
