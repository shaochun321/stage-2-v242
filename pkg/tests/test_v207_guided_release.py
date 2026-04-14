from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v207_registry_snapshot_has_release_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v207'
    assert snap['semantic']['version'] == 'v207'
    assert snap['residual']['version'] == 'v207'
    assert snap['information_chain']['version'] == 'v207'
    assert any(item['id'] == 'O016' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P013' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R024' for item in snap['residual']['residuals'])


def test_v207_scaling_gate_keeps_stage2_bounded_until_ready() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['baseline'], steps=4, stimulus_name='baseline')
    gate = result['stage2_scaling_gate']
    assert gate['release_mode'] in {'hold', 'bounded-progress', 'limited-scale-up'}
    assert gate['stage2_growth_budget'] >= 0.0
    assert 'how_stage2_can_grow' in result['simple_work_summary']


def test_v207_parallel_queue_includes_release_and_priority_residuals() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_pos'], steps=4, stimulus_name='translation_x_pos')
    ids = {row['residual_id'] for row in result['parallel_resolution_queue']}
    assert 'R024' in ids
    assert 'R025' in ids or 'R026' in ids


def test_v207_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v207_guided_release_parallel_execution as build

    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_guided_release_summary_v207.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v207'
    assert (tmp_path / 'v207_guided_release_store.sqlite').exists()
    assert 'plain_language_overview' in summary
