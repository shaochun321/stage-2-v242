from __future__ import annotations
import json
from pathlib import Path
from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli

def test_v212_registry_snapshot_has_drive_package_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v212'
    assert snap['semantic']['version'] == 'v212'
    assert snap['residual']['version'] == 'v212'
    assert snap['sidecar_probe']['version'] == 'v212'
    assert any(item['id'] == 'O021' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P018' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R039' for item in snap['residual']['residuals'])
    assert snap['sidecar_probe']['drive_package']['mode'] == 'forward_matched_numeric_drive_package'

def test_v212_drive_package_is_forward_matched_and_isolated() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_pos'], steps=4, stimulus_name='translation_x_pos')
    sidecar = result['sidecar_probe']
    assert sidecar['isolation_contract']['sandbox_only'] is True
    package = sidecar['drive_package_probe']['package']
    assert package['drive_family'] == 'translation_inertial_envelope_x'
    assert package['signal_budget_total'] > 0.0
    assert sidecar['drive_package_probe']['replayed_semantic']['semantic_label'] in {'translation_like', 'translation_like_shell_stressed', 'mixed_transition', 'static_like'}

def test_v212_shell_guarded_case_can_show_reactivation_gap() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')
    probe = result['sidecar_probe']['drive_package_probe']
    assert probe['semantic_reactivation_match_score'] >= 0.0
    assert probe['replayed_semantic']['semantic_label']

def test_v212_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v212_forward_drive_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_sidecar_drive_summary_v212.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v212'
    assert (tmp_path / 'v212_sidecar_drive_store.sqlite').exists()
    assert 'forward-matched' in summary['plain_language_overview']['what_we_are_doing']
