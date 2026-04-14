from __future__ import annotations
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
if not (BASE / 'stage1_baseline_quarter_step_local_basin_probing_audit_v116_analysis.json').exists():
    BASE = BASE.parent
    if not (BASE / 'stage1_baseline_quarter_step_local_basin_probing_audit_v116_analysis.json').exists():
        BASE = Path('/mnt/data')

def load():
    return json.loads((BASE / 'stage1_baseline_quarter_step_local_basin_probing_audit_v116_analysis.json').read_text())

def test_analysis_exists():
    assert (BASE / 'stage1_baseline_quarter_step_local_basin_probing_audit_v116_analysis.json').exists()

def test_zero_quarter_step_affine_residual():
    data = load()
    assert data['quarter_step_local_basin_probing_audit']['max_abs_quarter_step_affine_residual'] == 0.0

def test_every_interval_exact():
    data = load()
    rows = data['quarter_step_local_basin_probing_audit']['interval_quarter_trace']
    assert all(row['exact_quarter_step_consistency'] for row in rows)

def test_three_scale_consistency():
    data = load()
    assert data['quarter_step_local_basin_probing_audit']['three_scale_consistency_supported'] is True

def test_authoritative_phrase():
    data = load()
    assert 'quarter-step consistent' in data['authoritative_reading']

def test_stage2_closed():
    data = load()
    assert data['lineage']['stage2'] == 'closed'
