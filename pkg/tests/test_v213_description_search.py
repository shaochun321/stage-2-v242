from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v213_registry_snapshot_has_description_search_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v213'
    assert snap['semantic']['version'] == 'v213'
    assert snap['residual']['version'] == 'v213'
    assert snap['description_search']['version'] == 'v213'
    assert any(item['id'] == 'O022' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P019' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R042' for item in snap['residual']['residuals'])


def test_v213_description_search_runs_multi_seed_multi_model() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')
    desc = result['description_search']
    assert desc['mode'] == 'multi_seed_multi_model_description_search'
    assert len(desc['model_candidates']) == 4
    assert set(desc['seed_runs'].keys()) == {m['family'] for m in desc['model_candidates']}
    assert desc['best_model']['dominant_descriptor']


def test_v213_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v213_description_search_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_description_search_summary_v213.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v213'
    assert (tmp_path / 'v213_description_search_store.sqlite').exists()
    assert '不同种子和数理模型' in summary['plain_language_overview']['what_we_are_doing']
