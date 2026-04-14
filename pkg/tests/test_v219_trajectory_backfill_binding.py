from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v219_registry_snapshot_has_trajectory_backfill_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v219'
    assert snap['semantic']['version'] == 'v219'
    assert snap['residual']['version'] == 'v219'
    assert snap['trajectory_backfill']['version'] == 'v219'
    assert any(item['id'] == 'O028' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P025' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R062' for item in snap['residual']['residuals'])


def test_v219_history_sensitive_case_binds_to_concrete_backfill() -> None:
    sim = Stage2BranchSimulator()
    base = sim.run(sample_stimuli()['baseline'], steps=4, stimulus_name='baseline')
    shell = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')
    assert base['trajectory_backfill_binding']['whole_trajectory_required'] is False
    assert shell['trajectory_backfill_binding']['whole_trajectory_required'] is True
    assert 'bottom' in shell['trajectory_backfill_binding']['required_axes']
    assert 'readout' in shell['trajectory_backfill_binding']['required_axes']
    assert 'protocol' in shell['trajectory_backfill_binding']['required_axes']
    assert 'whole_trajectory_backfill_not_cleared' in shell['trajectory_backfill_binding']['release_blockers']
    assert 'trajectory_required_backfill' in {row['track'] for row in shell['construction_focus_guard']['primary_issue_board']}


def test_v219_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v219_trajectory_backfill_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_trajectory_backfill_summary_v219.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v219'
    assert (tmp_path / 'v219_trajectory_backfill_store.sqlite').exists()
    assert '具体 backfill 义务' in summary['plain_language_overview']['what_we_are_doing']
