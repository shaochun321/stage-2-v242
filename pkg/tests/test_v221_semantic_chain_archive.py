from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.semantic_chain_archive import build_semantic_chain_archive
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v221_registry_snapshot_has_semantic_chain_archive_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v221'
    assert snap['semantic']['version'] == 'v221'
    assert snap['residual']['version'] == 'v221'
    assert snap['semantic_chain_archive']['version'] == 'v221'


def test_v221_builds_detailed_semantic_chain_archive() -> None:
    archive = build_semantic_chain_archive()
    families = {row['semantic_family'] for row in archive['entities']}
    assert {'T_k', 'O_k', 'P_k', 'R_k'} <= families
    o001 = next(row for row in archive['entities'] if row['entity_id'] == 'O001')
    assert o001['introduced_in'].startswith('v')
    assert o001['last_seen_in'] == 'v221'
    assert len(o001['detailed_version_log']) >= 2
    assert 'v221' in o001['versions_present']


def test_v221_simulator_exposes_archive_summary() -> None:
    sim = Stage2BranchSimulator()
    shell = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')
    assert shell['semantic_chain_archive']['version'] == 'v221'
    assert 'archive_completeness_score' in shell['semantic_chain_archive']['summary']


def test_v221_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v221_semantic_chain_archive_parallel_execution as build

    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_semantic_chain_summary_v221.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v221'
    assert (tmp_path / 'v221_semantic_chain_store.sqlite').exists()
    assert (tmp_path / 'v221_semantic_chain_archive.sqlite').exists()
    assert (tmp_path / 'semantic_chain_archive_v221.json').exists()
