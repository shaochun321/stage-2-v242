from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v200_registry_snapshot_has_substrate_axis() -> None:
    snapshot = registry_snapshot()
    assert snapshot['substrate']['version'] == 'v200'
    assert snapshot['origin']['version'] == 'v200'
    assert snapshot['semantic']['version'] == 'v200'
    assert snapshot['residual']['version'] == 'v200'
    assert any(item['id'] == 'T004' for item in snapshot['substrate']['substrates'])
    assert any(item['id'] == 'O007' for item in snapshot['origin']['objects'])


def test_v200_substrate_trace_has_three_discrete_interface_strata() -> None:
    simulator = Stage2BranchSimulator()
    neg = simulator.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5)
    first = neg['substrate_trace'][0]
    strata = first['interface_bundle_discrete_strata']
    assert set(strata.keys()) == {'measurement', 'coupling', 'observability'}
    assert all(0.0 <= strata[name]['capture_strength'] <= 1.0 for name in strata)
    assert 'substrate_record_gap' in first
    assert 'temporal_continuity' in first


def test_v200_recursive_trace_includes_substrate_nodes_and_forward_transfer() -> None:
    simulator = Stage2BranchSimulator()
    neg = simulator.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5)
    trace = neg['recursive_correspondence_trace']
    assert trace['is_closed_loop'] is False
    assert any(node['node_id'].startswith('T@t') for node in trace['nodes'])
    assert any(edge['transform_type'] == 'substrate_to_origin_sampling' for edge in trace['edges'])
    assert any(edge['transform_type'] == 'residual_to_substrate_reinstantiation' for edge in trace['edges'])


def test_v200_parallel_repairs_address_temporal_or_sampling_loss() -> None:
    simulator = Stage2BranchSimulator()
    neg = simulator.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5)
    queue_ids = {row['residual_id'] for row in neg['parallel_resolution_queue'][:6]}
    assert 'R006' in queue_ids or 'R007' in queue_ids
    summary = neg['parallel_resolution_summary']
    assert 'temporal_gain' in summary
    assert 'record_gap_relief' in summary


def test_v200_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v200_recursive_substrate_parallel_execution as build

    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_recursive_substrate_parallel_execution_summary_v200.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v200'
    first_strata = summary['cases']['baseline']['substrate_trace']['first_strata']
    assert 'measurement' in first_strata and 'coupling' in first_strata and 'observability' in first_strata
