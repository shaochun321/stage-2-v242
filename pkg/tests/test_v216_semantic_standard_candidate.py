
from __future__ import annotations
import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v216_registry_snapshot_has_semantic_standard_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v216'
    assert snap['semantic']['version'] == 'v216'
    assert snap['residual']['version'] == 'v216'
    assert snap['semantic_standard']['version'] == 'v216'
    assert any(item['id'] == 'O025' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P022' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R051' for item in snap['residual']['residuals'])


def test_v216_baseline_is_nearly_convergent_but_shell_case_is_history_sensitive() -> None:
    sim = Stage2BranchSimulator()
    base = sim.run(sample_stimuli()['baseline'], steps=4, stimulus_name='baseline')['semantic_standard_candidate']
    shell = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')['semantic_standard_candidate']
    assert base['regime_assessment']['regime'] == 'snapshot_and_trajectory_nearly_convergent'
    assert shell['regime_assessment']['regime'] in {'history_sensitive_sparse_complex', 'full_trajectory_required_candidate'}
    assert shell['whole_edition_review']['partial_patch_allowed'] is False
    assert shell['whole_edition_review']['status'] == 'candidate_only'


def test_v216_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v216_semantic_standard_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_semantic_standard_summary_v216.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v216'
    assert (tmp_path / 'v216_semantic_standard_store.sqlite').exists()
    assert '整轨历史定义' in summary['plain_language_overview']['what_we_are_doing']
