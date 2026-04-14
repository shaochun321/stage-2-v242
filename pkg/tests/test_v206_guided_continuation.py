from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v206_registry_snapshot_has_guided_continuation_axis() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v206'
    assert snap['semantic']['version'] == 'v206'
    assert snap['residual']['version'] == 'v206'
    assert snap['information_chain']['version'] == 'v206'
    assert any(item['id'] == 'O014' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P011' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R021' for item in snap['residual']['residuals'])


def test_v206_guided_continuation_keeps_stage2_bounded() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['baseline'], steps=4, stimulus_name='baseline')
    assert result['information_chain_backfill']['continuation_mode'] == 'guided-continuation'
    assert result['material_operator_carrier']['operator_projection'] == 'operator-disciplined'
    assert result['material_operator_carrier']['overdelegation_risk'] == 0.0
    assert '继续提供主线基线' in result['simple_work_summary']['what_stage1_is_doing']


def test_v206_parallel_queue_includes_backfill_and_budget_residuals() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_pos'], steps=4, stimulus_name='translation_x_pos')
    ids = {row['residual_id'] for row in result['parallel_resolution_queue']}
    assert 'R021' in ids
    assert 'R022' in ids or 'R023' in ids


def test_v206_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v206_guided_continuation_parallel_execution as build

    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_guided_continuation_summary_v206.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v206'
    assert (tmp_path / 'v206_guided_continuation_store.sqlite').exists()
    assert 'plain_language_overview' in summary
