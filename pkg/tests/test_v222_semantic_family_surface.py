from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.semantic_family_surface import build_semantic_family_surface
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v222_registry_snapshot_has_family_surface() -> None:
    snap = registry_snapshot()
    assert snap["origin"]["version"] == "v222"
    assert snap["semantic_family_surface"]["version"] == "v222"


def test_v222_builds_matrix_primary_family_surface() -> None:
    surface = build_semantic_family_surface()
    assert surface["version"] == "v222"
    assert surface["policy"]["representation_policy"]["primary_form"] == "multidimensional_matrix"
    matrix = surface["matrix_primary"]["incidence_matrix"]
    assert len(matrix) == 4 and all(len(row) == 4 for row in matrix)
    assert surface["derived_views"]["flow_surface_allowed"] is False


def test_v222_simulator_exposes_family_surface_summary() -> None:
    sim = Stage2BranchSimulator()
    shell = sim.run(sample_stimuli()["translation_x_neg_shell0_placeholder"], steps=4, stimulus_name="translation_x_neg_shell0_placeholder")
    assert shell["semantic_family_surface"]["version"] == "v222"
    assert "archive_completeness_score" in shell["semantic_family_surface"]["summary"]


def test_v222_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v222_semantic_family_surface_parallel_execution as build

    monkeypatch.setattr(build, "OUTDIR", tmp_path)
    build.main()
    summary = json.loads((tmp_path / "stage2_semantic_family_surface_summary_v222.json").read_text(encoding="utf-8"))
    assert summary["version"] == "v222"
    assert (tmp_path / "v222_semantic_family_surface_store.sqlite").exists()
    assert (tmp_path / "semantic_family_surface_v222.json").exists()
