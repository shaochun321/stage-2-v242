from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v205_registry_snapshot_has_information_chain_axis() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v205'
    assert snap['semantic']['version'] == 'v205'
    assert snap['residual']['version'] == 'v205'
    assert snap['meta_neural']['version'] == 'v205'
    assert snap['reader_audit']['version'] == 'v205'
    assert snap['information_chain']['version'] == 'v205'
    assert any(item['id'] == 'O012' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P009' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R018' for item in snap['residual']['residuals'])


def test_v205_information_chain_binds_stage2_material_operator() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5, stimulus_name='translation_x_neg_shell0_placeholder')
    info = result['information_chain_alignment']
    op = result['material_operator_carrier']
    assert info['status'] in {'aligned-but-incomplete', 'deferred-backfill-required', 'misaligned'}
    assert info['continuation_policy']['completion_required_for_full_stage1_stage2_alignment'] is True
    assert op['stage2_role'] == 'physical_operator_carrier'
    assert op['semantic_source'] == 'reader_audit_and_information_chain_only'
    assert op['allocations']['matrix_operator']['material'] == 'operator_matrix_lane'


def test_v205_parallel_queue_includes_information_chain_residuals() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5, stimulus_name='translation_x_neg_shell0_placeholder')
    ids = {row['residual_id'] for row in result['parallel_resolution_queue']}
    assert 'R018' in ids
    assert 'R019' in ids
    assert 'R020' in ids


def test_v205_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v205_information_chain_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_information_chain_parallel_execution_summary_v205.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v205'
    assert (tmp_path / 'v205_information_chain_store.sqlite').exists()
    assert 'material_operator_projection' in summary['cases']['baseline']
