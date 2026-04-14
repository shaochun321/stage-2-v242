from __future__ import annotations
import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v215_registry_snapshot_has_history_probe_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v215'
    assert snap['semantic']['version'] == 'v215'
    assert snap['residual']['version'] == 'v215'
    assert snap['history_probe']['version'] == 'v215'
    assert any(item['id'] == 'O024' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P021' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R048' for item in snap['residual']['residuals'])


def test_v215_shell_stressed_case_is_history_probe_candidate() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')
    probe = result['history_defined_probe']
    assert probe['history_dependence_suspected'] is True
    assert probe['history_replay']['semantic_reactivation_match_score'] >= probe['forward_replay']['semantic_reactivation_match_score']
    assert probe['semantic_standard_review']['status'] == 'pending_review'


def test_v215_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v215_history_defined_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_history_defined_summary_v215.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v215'
    assert (tmp_path / 'v215_history_defined_store.sqlite').exists()
    assert '历史态' in summary['plain_language_overview']['what_we_are_doing']
