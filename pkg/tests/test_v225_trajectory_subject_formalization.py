from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v225_registry_snapshot_has_subject_formalization() -> None:
    snap = registry_snapshot()
    assert snap["origin"]["version"] == "v225"
    assert snap["trajectory_subject_formalization"]["version"] == "v225"


def test_v225_subject_formalization_bounds_complex_case() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()["translation_x_neg_shell0_placeholder"], steps=4, stimulus_name="translation_x_neg_shell0_placeholder")
    form = result["trajectory_subject_formalization"]
    subj = result["trajectory_subject_record"]
    assert form["assessment"]["status"] == "preformalization-bounded"
    assert form["assessment"]["effective_subject_clarity"] <= form["assessment"]["subject_clarity_ceiling"]
    assert subj["assessment"]["whole_trajectory_required"] is True


def test_v225_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v225_trajectory_subject_formalization_parallel_execution as build

    monkeypatch.setattr(build, "OUTDIR", tmp_path)
    build.main()
    payload = json.loads((tmp_path / "stage2_trajectory_subject_formalization_summary_v225.json").read_text(encoding="utf-8"))
    assert payload["version"] == "v225"
    assert payload["cases"]["translation_x_neg_shell0_placeholder"]["trajectory_subject_formalization"]["assessment"]["status"] == "preformalization-bounded"
