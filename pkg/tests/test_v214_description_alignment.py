from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v214_registry_snapshot_has_description_alignment_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v214'
    assert snap['semantic']['version'] == 'v214'
    assert snap['residual']['version'] == 'v214'
    assert snap['description_alignment']['version'] == 'v214'
    assert any(item['id'] == 'O023' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P020' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R045' for item in snap['residual']['residuals'])


def test_v214_description_alignment_translates_sidecar_description() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')
    alignment = result['description_alignment']
    assert alignment['mode'] == 'reader_audit_description_alignment'
    assert alignment['issue_board_label']
    assert alignment['reader_phrase']
    assert alignment['promotion_lane'] in {'candidate_for_issue_board', 'hold_for_governance', 'sidecar_only'}


def test_v214_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v214_description_alignment_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_description_alignment_summary_v214.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v214'
    assert (tmp_path / 'v214_description_alignment_store.sqlite').exists()
    assert 'reader/audit 能使用的问题语言' in summary['plain_language_overview']['what_we_are_doing']
