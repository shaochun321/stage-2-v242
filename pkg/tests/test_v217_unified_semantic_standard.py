from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v217_registry_snapshot_has_unified_standard_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v217'
    assert snap['semantic']['version'] == 'v217'
    assert snap['residual']['version'] == 'v217'
    assert snap['semantic_standard']['version'] == 'v217'
    assert any(item['id'] == 'O026' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P023' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R056' for item in snap['residual']['residuals'])


def test_v217_unified_standard_uses_shortcut_only_for_convergent_cases() -> None:
    sim = Stage2BranchSimulator()
    base = sim.run(sample_stimuli()['baseline'], steps=4, stimulus_name='baseline')['semantic_standard_candidate']
    shell = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')['semantic_standard_candidate']
    assert base['current_standard'] == 'trajectory_governed_projection_unified'
    assert base['snapshot_shortcut']['allowed'] is True
    assert base['trajectory_capacity']['whole_trajectory_required'] is False
    assert shell['snapshot_shortcut']['allowed'] is False
    assert shell['trajectory_capacity']['whole_trajectory_required'] is True
    assert shell['whole_edition_review']['partial_patch_allowed'] is False
    assert shell['whole_edition_review']['status'] == 'unified_standard_active'


def test_v217_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v217_unified_semantic_standard_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_unified_semantic_standard_summary_v217.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v217'
    assert (tmp_path / 'v217_unified_semantic_standard_store.sqlite').exists()
    assert '整轨受控投影' in summary['plain_language_overview']['what_we_are_doing']
