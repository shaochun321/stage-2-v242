from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v199_registry_snapshot_has_recursive_axes() -> None:
    snapshot = registry_snapshot()
    assert snapshot['origin']['version'] == 'v199'
    assert snapshot['semantic']['version'] == 'v199'
    assert snapshot['residual']['version'] == 'v199'
    assert any(obj['id'] == 'O006' for obj in snapshot['origin']['objects'])
    assert any('recursive_transfer_targets' in obj for obj in snapshot['semantic']['programs'])


def test_v199_semantic_projection_and_recursive_trace_match_expected_cases() -> None:
    simulator = Stage2BranchSimulator()
    baseline = simulator.run(sample_stimuli()['baseline'], steps=4)
    pos = simulator.run(sample_stimuli()['translation_x_pos'], steps=4)
    neg = simulator.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5)
    assert baseline['semantic_projection']['semantic_label'] == 'static_like'
    assert pos['semantic_projection']['semantic_label'] == 'translation_like'
    assert neg['semantic_projection']['semantic_label'] == 'translation_like_shell_stressed'
    trace = neg['recursive_correspondence_trace']
    assert trace['is_closed_loop'] is False
    assert any(node['node_id'].startswith('O_shell0@t') for node in trace['nodes'])
    assert any(edge['source_step'] < edge['target_step'] for edge in trace['edges'])


def test_v199_recursive_trace_carries_state_information_mass() -> None:
    simulator = Stage2BranchSimulator()
    neg = simulator.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5)
    trace = neg['recursive_correspondence_trace']
    assert all(node['state_information_mass'] >= 0.0 for node in trace['nodes'])
    assert all(edge['carried_information_mass'] >= 0.0 for edge in trace['edges'])
    assert all(edge['target_step'] >= edge['source_step'] for edge in trace['edges'])


def test_v199_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v199_recursive_parallel_execution as build

    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_recursive_parallel_execution_summary_v199.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v199'
    assert summary['cases']['translation_x_neg_shell0_placeholder']['recursive_trace']['is_closed_loop'] is False
    assert summary['cases']['translation_x_pos']['semantic_label'] == 'translation_like'
