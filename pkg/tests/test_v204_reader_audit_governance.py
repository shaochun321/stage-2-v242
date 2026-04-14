from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v204_registry_snapshot_has_reader_audit_axis() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v204'
    assert snap['semantic']['version'] == 'v204'
    assert snap['residual']['version'] == 'v204'
    assert snap['meta_neural']['version'] == 'v204'
    assert snap['reader_audit']['version'] == 'v204'
    assert snap['layer_policy']['stage2_governance_mode'] == 'reader_audit_primary'
    assert any(item['id'] == 'O011' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P008' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R015' for item in snap['residual']['residuals'])


def test_v204_reader_audit_governs_stage2_not_reverse() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5, stimulus_name='translation_x_neg_shell0_placeholder')
    gov = result['stage2_governance']
    assert gov['operation_mode'] == 'reader_audit_primary_stage2_subordinate'
    assert gov['governed_meta_neural_system']['carrier_authority'] == 'subordinate'
    assert gov['governed_meta_neural_system']['independent_promotion_allowed'] is False
    assert gov['governed_semantic_projection']['governance_projection'] in {'audit-held', 'exception-held', 'reader-cleared'}
    assert 'object_boundary_register' in gov['reader_snapshot']


def test_v204_parallel_queue_includes_governance_residuals() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5, stimulus_name='translation_x_neg_shell0_placeholder')
    ids = {row['residual_id'] for row in result['parallel_resolution_queue']}
    assert 'R015' in ids
    assert 'R016' in ids
    assert 'R017' in ids


def test_v204_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v204_reader_audit_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_reader_audit_parallel_execution_summary_v204.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v204'
    assert (tmp_path / 'v204_reader_audit_store.sqlite').exists()
    assert 'governance_projection' in summary['cases']['baseline']
