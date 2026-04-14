from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v203_registry_snapshot_has_meta_neural_axis_and_versions() -> None:
    snapshot = registry_snapshot()
    assert snapshot['substrate']['version'] == 'v203'
    assert snapshot['origin']['version'] == 'v203'
    assert snapshot['semantic']['version'] == 'v203'
    assert snapshot['residual']['version'] == 'v203'
    assert snapshot['meta_neural']['version'] == 'v203'
    assert snapshot['meta_neural']['design_basis']['polarity'] == 'none'
    assert snapshot['meta_neural']['design_basis']['memristive_enabled'] is False
    assert any(item['id'] == 'O010' for item in snapshot['origin']['objects'])
    assert any(item['id'] == 'P007' for item in snapshot['semantic']['programs'])
    assert any(item['id'] == 'R012' for item in snapshot['residual']['residuals'])


def test_v203_meta_neural_system_satisfies_capacity_and_uses_mirror_pooling() -> None:
    simulator = Stage2BranchSimulator()
    result = simulator.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5)
    meta = result['meta_neural_system']
    assert meta['capacity_satisfied'] is True
    assert meta['total_information_capacity'] >= meta['unit_information_target']['effective_target']
    assert meta['design_basis']['polarity'] == 'none'
    assert meta['design_basis']['memristive_enabled'] is False
    assert meta['mirror_capture_total'] > 0.0
    assert 0.0 <= meta['pulse_inductance_match_score'] <= 1.0


def test_v203_parallel_queue_can_include_meta_neural_residuals() -> None:
    simulator = Stage2BranchSimulator()
    result = simulator.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=5)
    queue_ids = {row['residual_id'] for row in result['parallel_resolution_queue'][:10]}
    assert 'R012' in {row['residual_id'] for row in result['parallel_resolution_queue']}
    assert 'R013' in {row['residual_id'] for row in result['parallel_resolution_queue']}
    assert result['meta_neural_system']['meta_neural_projection'] in {
        'capacity-satisfied',
        'capacity-soft',
        'mirror-overloaded',
    }


def test_v203_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v203_meta_neural_parallel_execution as build

    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_meta_neural_parallel_execution_summary_v203.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v203'
    first_case = summary['cases']['baseline']
    assert 'meta_neural_projection' in first_case
    assert 'capacity_satisfied' in first_case
    assert (tmp_path / 'v203_meta_neural_store.sqlite').exists()
