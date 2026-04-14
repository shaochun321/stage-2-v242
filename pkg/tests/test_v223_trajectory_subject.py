from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.trajectory_subject_record import build_trajectory_subject_record
from cell_sphere_core.stage2.semantic_chain_archive import build_semantic_chain_archive
from cell_sphere_core.stage2.semantic_family_surface import build_semantic_family_surface


def test_v223_registry_snapshot_has_trajectory_subject() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v223'
    assert snap['trajectory_subject']['version'] == 'v223'


def test_v223_builds_trajectory_subject_record() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')
    record = build_trajectory_subject_record(
        'translation_x_neg_shell0_placeholder',
        result['observed_metrics'],
        result['substrate_trace'],
        result['substrate_transition_trace'],
        result['information_chain_alignment'],
        result['semantic_standard_candidate'],
        result['trajectory_standard_binding'],
        build_semantic_chain_archive(),
        build_semantic_family_surface(),
    )
    assert record['version'] == 'v223'
    assert record['subject_policy']['primary_subject'] == 'energy_information_whole_trajectory'
    assert record['assessment']['whole_trajectory_primary'] is True


def test_v223_simulator_exposes_trajectory_subject_record() -> None:
    sim = Stage2BranchSimulator()
    shell = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')
    assert shell['trajectory_subject_record']['version'] == 'v223'
    assert 'subject_clarity' in shell['trajectory_subject_record']['assessment']


def test_v223_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v223_trajectory_subject_parallel_execution as build

    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_trajectory_subject_summary_v223.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v223'
    assert (tmp_path / 'v223_trajectory_subject_store.sqlite').exists()
    assert (tmp_path / 'trajectory_subject_record_v223.json').exists()
