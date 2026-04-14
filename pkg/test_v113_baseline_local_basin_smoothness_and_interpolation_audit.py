from __future__ import annotations
import json
from pathlib import Path

BASE = Path('/mnt/data')

def load():
    return json.loads((BASE / 'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json').read_text())

def test_analysis_exists():
    assert (BASE / 'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json').exists()

def test_c0_supported():
    data = load()
    assert data['local_basin_smoothness_and_interpolation_audit']['continuity_supported'] is True

def test_c1_not_supported():
    data = load()
    assert data['local_basin_smoothness_and_interpolation_audit']['c1_smoothness_supported'] is False

def test_piecewise_affine_exact_fit():
    data = load()
    assert data['local_basin_smoothness_and_interpolation_audit']['piecewise_affine_interpolant']['exact_sample_fit_max_error'] == 0.0

def test_quadratic_fit_has_nontrivial_error():
    data = load()
    assert data['local_basin_smoothness_and_interpolation_audit']['single_quadratic_interpolant']['max_abs_sample_error'] > 0.05

def test_next_step_mentions_v114():
    data = load()
    assert 'v114' in data['next_default_step']
