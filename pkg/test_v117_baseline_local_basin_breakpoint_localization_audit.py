from __future__ import annotations
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
if not (BASE / "stage1_baseline_local_basin_breakpoint_localization_audit_v117_analysis.json").exists():
    BASE = BASE.parent

def load():
    return json.loads((BASE / 'stage1_baseline_local_basin_breakpoint_localization_audit_v117_analysis.json').read_text())

def test_analysis_exists():
    assert (BASE / 'stage1_baseline_local_basin_breakpoint_localization_audit_v117_analysis.json').exists()

def test_breakpoint_locations():
    data = load()
    audit = data['breakpoint_localization_audit']
    assert audit['left_breakpoint_estimate'] == 0.26
    assert audit['right_breakpoint_estimate'] == 0.28

def test_flat_core_interval():
    data = load()
    assert data['breakpoint_localization_audit']['plateau_interval'] == [0.26, 0.28]

def test_piecewise_affine_supported():
    data = load()
    assert data['breakpoint_localization_audit']['piecewise_affine_breakpoint_model_supported'] is True

def test_authoritative_phrase():
    data = load()
    assert 'exactly two breakpoints' in data['authoritative_reading']

def test_stage2_closed():
    data = load()
    assert data['lineage']['stage2'] == 'closed'
