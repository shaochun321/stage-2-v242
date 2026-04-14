
from __future__ import annotations
import json
from pathlib import Path

BASE = Path('/mnt/data')


def load():
    return json.loads((BASE / 'stage1_baseline_local_basin_curvature_audit_v112_analysis.json').read_text())


def test_analysis_exists():
    assert (BASE / 'stage1_baseline_local_basin_curvature_audit_v112_analysis.json').exists()


def test_core_transition_points():
    data = load()
    assert data['local_basin_curvature_audit']['core_transition_points'] == [0.26, 0.28]


def test_shoulder_points_zero_curvature():
    data = load()
    second = {row['competition_shift']: row['depth_second_difference'] for row in data['local_basin_curvature_audit']['second_differences']}
    assert second[0.24] == 0.0
    assert second[0.30] == 0.0


def test_core_points_negative_curvature():
    data = load()
    second = {row['competition_shift']: row['depth_second_difference'] for row in data['local_basin_curvature_audit']['second_differences']}
    assert second[0.26] < 0
    assert second[0.28] < 0


def test_not_smooth_parabola():
    data = load()
    assert data['local_basin_curvature_audit']['smooth_parabola_supported'] is False


def test_next_step():
    data = load()
    assert 'v113' in data['next_default_step']
