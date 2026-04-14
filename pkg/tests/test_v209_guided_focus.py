from __future__ import annotations
import json
from pathlib import Path
from cell_sphere_core.stage2.registries import registry_snapshot
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli

def test_v209_registry_snapshot_has_focus_surface() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v209'
    assert snap['semantic']['version'] == 'v209'
    assert snap['residual']['version'] == 'v209'
    assert snap['information_chain']['version'] == 'v209'
    assert snap['focus']['version'] == 'v209'
    assert any(item['id'] == 'O018' for item in snap['origin']['objects'])
    assert any(item['id'] == 'P015' for item in snap['semantic']['programs'])
    assert any(item['id'] == 'R030' for item in snap['residual']['residuals'])

def test_v209_focus_guard_keeps_self_repair_secondary() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_pos'], steps=4, stimulus_name='translation_x_pos')
    focus = result['construction_focus_guard']
    assert focus['self_repair_primary_allowed'] is False
    assert focus['dominant_driver'] in {'information_chain_backfill', 'reader_audit_governance', 'material_operator_discipline', 'monitor_only'}
    assert focus['allowed_supportive_repairs_per_cycle'] <= 3

def test_v209_queue_includes_focus_residuals() -> None:
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_pos'], steps=4, stimulus_name='translation_x_pos')
    ids = {row['residual_id'] for row in result['parallel_resolution_queue']}
    assert 'R030' in ids
    assert 'R031' in ids or 'R032' in ids

def test_v209_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v209_guided_focus_parallel_execution as build
    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    summary = json.loads((tmp_path / 'stage2_guided_focus_summary_v209.json').read_text(encoding='utf-8'))
    assert summary['version'] == 'v209'
    assert (tmp_path / 'v209_guided_focus_store.sqlite').exists()
    assert 'what_we_are_not_doing' in summary['plain_language_overview']
