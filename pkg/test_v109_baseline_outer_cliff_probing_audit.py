from __future__ import annotations
from pathlib import Path
import json
from reader_baseline_outer_cliff_probing_v109 import accepted_band, hidden_outer_shelf_found, full_cliff_points, status_summary


def test_v109_analysis_exists():
    assert Path('/mnt/data/stage1_baseline_outer_cliff_probing_audit_v109_analysis.json').exists()


def test_v109_trace_exists():
    assert Path('/mnt/data/BASELINE_OUTER_CLIFF_PROBING_TRACE_STAGE1_v109.json').exists()


def test_band_is_frozen_reference():
    assert accepted_band() == [0.22, 0.24, 0.26, 0.28, 0.3, 0.32]


def test_no_hidden_outer_shelf():
    assert hidden_outer_shelf_found() is False


def test_full_cliff_points_have_zero_cover():
    pts = full_cliff_points()
    assert pts['left']['phi_cover_ratio'] == 0.0
    assert pts['right']['phi_cover_ratio'] == 0.0
    assert pts['left']['stable_cover_windows'] == 0
    assert pts['right']['stable_cover_windows'] == 0


def test_status_summary_flags():
    s = status_summary()
    assert s['band_is_local_basin'] is True
    assert s['first_step_outside_band_partial'] is True
    assert s['second_step_outside_band_full_cliff'] is True
