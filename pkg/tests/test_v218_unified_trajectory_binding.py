from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v218_registry_snapshot_has_trajectory_binding_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v218'
    assert snap['semantic']['version'] == 'v218'
    assert snap['residual']['version'] == 'v218'
    assert snap['semantic_standard']['version'] == 'v218'
    assert snap['trajectory_binding']['version'] == 'v218'
    assert any(item['id'] == 'O027' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P024' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R059' for item in snap['residual']['residuals'])


def test_v218_binding_puts_history_sensitive_case_on_issue_board() -> None:
    sim = Stage2BranchSimulator()
    base = sim.run(sample_stimuli()['baseline'], steps=4, stimulus_name='baseline')
    shell = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')
    assert base['trajectory_standard_binding']['snapshot_shortcut_allowed'] is True
    assert 'unified_trajectory_standard_binding' not in {row['track'] for row in base['construction_focus_guard']['primary_issue_board']}
    assert shell['trajectory_standard_binding']['whole_trajectory_required'] is True
    assert shell['trajectory_standard_binding']['issue_board_required'] is True
    assert 'whole_trajectory_binding_not_cleared' in shell['trajectory_standard_binding']['release_blockers']
    assert 'unified_trajectory_standard_binding' in {row['track'] for row in shell['construction_focus_guard']['primary_issue_board']}


def test_v218_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v218_unified_trajectory_binding_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_unified_trajectory_binding_summary_v218.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v218'
    assert (tmp_path / 'v218_unified_trajectory_binding_store.sqlite').exists()
    assert '放行门和主问题板' in summary['plain_language_overview']['what_we_are_doing']
