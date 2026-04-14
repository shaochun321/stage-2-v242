from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v208_registry_snapshot_has_budget_ladder_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v208'
    assert snap['semantic']['version'] == 'v208'
    assert snap['residual']['version'] == 'v208'
    assert snap['information_chain']['version'] == 'v208'
    assert any(item['id'] == 'O017' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P014' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R027' for item in snap['residual']['residuals'])


def test_v208_scaling_gate_exposes_release_tier_and_budget_band() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_pos'], steps=4, stimulus_name='translation_x_pos')
    gate = result['stage2_scaling_gate']
    assert gate['release_tier'] in {'hold', 'bounded-progress-low', 'bounded-progress-high', 'limited-scale-up-low', 'limited-scale-up-medium'}
    assert isinstance(gate['budget_band'], list) and len(gate['budget_band']) == 2
    assert gate['allowed_parallel_operator_units'] >= 0


def test_v208_parallel_queue_includes_release_tier_residuals() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_pos'], steps=4, stimulus_name='translation_x_pos')
    ids = {row['residual_id'] for row in result['parallel_resolution_queue']}
    assert 'R027' in ids
    assert 'R028' in ids or 'R029' in ids


def test_v208_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v208_guided_release_parallel_execution as build

    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_guided_release_summary_v208.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v208'
    assert (tmp_path / 'v208_guided_release_store.sqlite').exists()
    assert 'plain_language_overview' in summary
