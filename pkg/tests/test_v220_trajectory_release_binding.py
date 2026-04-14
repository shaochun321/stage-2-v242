from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v220_registry_snapshot_has_trajectory_release_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v220'
    assert snap['semantic']['version'] == 'v220'
    assert snap['residual']['version'] == 'v220'
    assert snap['trajectory_release']['version'] == 'v220'


def test_v220_history_sensitive_case_binds_release_to_backfill_progress() -> None:
    sim = Stage2BranchSimulator()
    base = sim.run(sample_stimuli()['baseline'], steps=4, stimulus_name='baseline')
    shell = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')
    assert base['trajectory_release_binding']['whole_trajectory_required'] is False
    assert shell['trajectory_release_binding']['whole_trajectory_required'] is True
    assert shell['trajectory_release_binding']['eligible_release_ceiling'] == 'bounded-progress-low'
    assert 'trajectory_backfill_progress_below_bounded_progress_floor' in shell['trajectory_release_binding']['release_blockers']
    assert 'trajectory_release_progress' in {row['track'] for row in shell['construction_focus_guard']['primary_issue_board']}
    assert shell['stage2_scaling_gate']['trajectory_release_ceiling'] == 'bounded-progress-low'


def test_v220_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v220_trajectory_release_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_trajectory_release_summary_v220.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v220'
    assert (tmp_path / 'v220_trajectory_release_store.sqlite').exists()
    assert 'backfill 进度直接绑到 release 升级条件' in summary['plain_language_overview']['what_we_are_doing']
