from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v201_registry_snapshot_has_transfer_axis() -> None:
    snapshot = registry_snapshot()
    assert snapshot['substrate']['version'] == 'v201'
    assert snapshot['transfer']['version'] == 'v201'
    assert snapshot['origin']['version'] == 'v201'
    assert snapshot['semantic']['version'] == 'v201'
    assert snapshot['residual']['version'] == 'v201'
    assert any(item['id'] == 'X004' for item in snapshot['transfer']['transfer_rules'])
    assert any(item['id'] == 'T006' for item in snapshot['substrate']['substrates'])


def test_v201_substrate_transition_trace_has_accounting() -> None:
    simulator = Stage2BranchSimulator()
    neg = simulator.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5)
    first = neg['substrate_transition_trace'][0]
    assert 0.0 <= first['information_retention_ratio'] <= 1.0
    assert 0.0 <= first['latent_remainder_ratio'] <= 1.0
    assert first['conserved_information_mass'] >= 0.0
    assert first['dissipated_information_mass'] >= 0.0
    assert len(first['channel_correspondence']) == 3


def test_v201_recursive_trace_includes_substrate_slice_transfer_edges() -> None:
    simulator = Stage2BranchSimulator()
    neg = simulator.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5)
    trace = neg['recursive_correspondence_trace']
    transfer_edges = [edge for edge in trace['edges'] if edge['transform_type'] == 'substrate_slice_transfer']
    assert trace['is_closed_loop'] is False
    assert transfer_edges
    assert all('conserved_information_mass' in edge for edge in transfer_edges)
    assert all('latent_remainder_ratio' in edge for edge in transfer_edges)


def test_v201_parallel_repairs_include_transfer_or_observability_items() -> None:
    simulator = Stage2BranchSimulator()
    neg = simulator.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5)
    queue_ids = {row['residual_id'] for row in neg['parallel_resolution_queue'][:8]}
    assert 'R008' in queue_ids or 'R009' in queue_ids
    summary = neg['parallel_resolution_summary']
    assert 'retention_gain' in summary
    assert 'latent_remainder_relief' in summary


def test_v201_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v201_recursive_transfer_parallel_execution as build

    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_recursive_transfer_parallel_execution_summary_v201.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v201'
    first_transition = summary['cases']['baseline']['substrate_transition_trace']['first_transition']
    assert first_transition is not None
    assert 'dominant_transition_mode' in first_transition
