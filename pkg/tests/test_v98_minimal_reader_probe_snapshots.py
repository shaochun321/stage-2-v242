from __future__ import annotations

import json
import zipfile
from pathlib import Path
import sys

ROOT = Path('/mnt/data') if (Path('/mnt/data') / 'stage1_minimal_reader_probe_snapshots_v98_analysis.json').exists() else Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import reader_probe_snapshots_v98 as mod  # type: ignore


def load_analysis() -> dict:
    return json.loads((ROOT / 'stage1_minimal_reader_probe_snapshots_v98_analysis.json').read_text(encoding='utf-8'))


def test_analysis_exists() -> None:
    assert (ROOT / 'stage1_minimal_reader_probe_snapshots_v98_analysis.json').exists()


def test_baseline_snapshot_reasons() -> None:
    data = load_analysis()
    snap = data['snapshot_registry']['baseline_semantic_core_probe']
    assert snap['current_status'] == 'not_accepted'
    assert 'phi_cover_zero' in snap['current_reasons']
    assert 'conversion_without_repair' in snap['current_reasons']
    assert snap['required_levels'] == ['L1_chart_state', 'L3_semantic_probe_ledger', 'L4_external_reality_binding']


def test_rotation_snapshot_reasons() -> None:
    data = load_analysis()
    snap = data['snapshot_registry']['rotation_support_continuity_probe']
    assert snap['current_status'] == 'not_accepted'
    assert 'at_partial_rescue_boundary' in snap['current_reasons']
    assert 'support_continuity_not_beyond_current_boundary' in snap['current_reasons']
    assert snap['acceptance_thresholds']['cover_gain_vs_local_only']['value'] == 0.25


def test_module_registry_validation_passes() -> None:
    reg = mod.build_registry()
    assert reg['baseline_semantic_core_probe']['validation']['passes'] is True
    assert reg['rotation_support_continuity_probe']['validation']['passes'] is True


def test_trace_examples_cover_required_levels() -> None:
    reg = mod.build_registry()
    traces = reg['state_trace_examples']
    baseline_levels = {row['level_id'] for row in traces['baseline_semantic_core_probe']}
    rotation_levels = {row['level_id'] for row in traces['rotation_support_continuity_probe']}
    assert {'L0_measurement_event', 'L1_chart_state', 'L3_semantic_probe_ledger', 'L4_external_reality_binding'} <= baseline_levels
    assert {'L0_measurement_event', 'L1_chart_state', 'L2_support_boundary_ledger', 'L4_external_reality_binding'} <= rotation_levels


def test_full_bundle_structure_if_present() -> None:
    full_zip = ROOT / 'cell_sphere_core_stage1_restart_full_v98.zip'
    if not full_zip.exists():
        return
    with zipfile.ZipFile(full_zip) as zf:
        names = set(zf.namelist())
    assert 'docs/PROJECT_HANDOFF_STAGE1_v98.md' in names
    assert 'scripts/build_v98_all.py' in names
    assert 'src/cell_sphere_core/reader_probe_snapshots_v98.py' in names
    assert 'tests/test_v98_minimal_reader_probe_snapshots.py' in names
