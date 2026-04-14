from __future__ import annotations
import json
from pathlib import Path
from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli

def test_v210_registry_snapshot_has_direct_chain_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v210'
    assert snap['semantic']['version'] == 'v210'
    assert snap['residual']['version'] == 'v210'
    assert snap['direct_chain']['version'] == 'v210'
    assert any(item['id'] == 'O019' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P016' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R033' for item in snap['residual']['residuals'])

def test_v210_direct_chain_contract_is_state_only() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_pos'], steps=4, stimulus_name='translation_x_pos')
    chain = result['direct_chain_contract']
    assert chain['semantic_authority'] == 'reader_audit_external_only'
    assert chain['direct_semantic_promotion_allowed'] is False
    assert chain['route_present'] is True
    assert len(chain['state_correspondence']) == 5

def test_v210_queue_includes_direct_chain_residuals() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_pos'], steps=4, stimulus_name='translation_x_pos')
    ids = {row['residual_id'] for row in result['parallel_resolution_queue']}
    assert 'R033' in ids
    assert 'R034' in ids or 'R035' in ids

def test_v210_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v210_direct_chain_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_direct_chain_summary_v210.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v210'
    assert (tmp_path / 'v210_direct_chain_store.sqlite').exists()
    assert 'what_we_are_not_doing' in summary['plain_language_overview']
