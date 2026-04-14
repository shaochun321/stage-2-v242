from __future__ import annotations
import json
from pathlib import Path
from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli

def test_v211_registry_snapshot_has_sidecar_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v211'
    assert snap['semantic']['version'] == 'v211'
    assert snap['residual']['version'] == 'v211'
    assert snap['sidecar_probe']['version'] == 'v211'
    assert any(item['id'] == 'O020' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P017' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R036' for item in snap['residual']['residuals'])

def test_v211_sidecar_is_isolated_and_numeric() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_pos'], steps=4, stimulus_name='translation_x_pos')
    sidecar = result['sidecar_probe']
    assert sidecar['isolation_contract']['sandbox_only'] is True
    assert sidecar['isolation_contract']['mainline_mutation_allowed'] is False
    assert sidecar['behavior_probe']['total_drive'] > 0.0
    assert sidecar['behavior_probe']['predicted_behavior'] in {'translation_drive','translation_shell_guarded','static_hold','uncertain_hold'}

def test_v211_masking_probe_changes_state_surface() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_pos'], steps=4, stimulus_name='translation_x_pos')
    masking = result['sidecar_probe']['masking_probe']
    assert masking['fragility_score'] >= 0.0
    assert len(masking['schemes']) >= 3
    labels = {row['activated_state']['semantic_label_proxy'] for row in masking['schemes']}
    assert labels

def test_v211_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v211_sidecar_probe_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_sidecar_probe_summary_v211.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v211'
    assert (tmp_path / 'v211_sidecar_probe_store.sqlite').exists()
    assert 'what_we_are_not_doing' in summary['plain_language_overview']
