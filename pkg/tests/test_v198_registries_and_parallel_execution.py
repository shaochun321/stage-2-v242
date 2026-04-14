from __future__ import annotations

from pathlib import Path
import json

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli

ROOT = Path(__file__).resolve().parents[1]


def test_v198_registry_snapshot_has_three_axes() -> None:
    snapshot = registry_snapshot()
    assert snapshot['origin']['version'] == 'v198'
    assert snapshot['semantic']['version'] == 'v198'
    assert snapshot['residual']['version'] == 'v198'
    assert any(obj['name'] == 'classification_margin' for obj in snapshot['origin']['objects'])


def test_v198_semantic_projection_matches_expected_cases() -> None:
    simulator = Stage2BranchSimulator()
    baseline = simulator.run(sample_stimuli()['baseline'], steps=4)
    pos = simulator.run(sample_stimuli()['translation_x_pos'], steps=4)
    neg = simulator.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5)
    assert baseline['semantic_projection']['semantic_label'] == 'static_like'
    assert pos['semantic_projection']['semantic_label'] == 'translation_like'
    assert neg['semantic_projection']['semantic_label'] == 'translation_like_shell_stressed'
    assert neg['parallel_resolution_queue'][0]['residual_id'] in {'R003', 'R002'}


def test_v198_micro_patch_execution_relieves_stress_or_alignment() -> None:
    simulator = Stage2BranchSimulator()
    neg = simulator.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5)
    summary = neg['parallel_resolution_summary']
    assert summary['alignment_relief'] > 0 or summary['shell_stress_relief'] > 0
    assert neg['micro_patch_effects']['applied_patches']


def test_v198_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v198_parallel_execution as build

    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_parallel_execution_summary_v198.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v198'
    assert summary['cases']['translation_x_neg_shell0_placeholder']['semantic_label'] == 'translation_like_shell_stressed'
