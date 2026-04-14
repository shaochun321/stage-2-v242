from __future__ import annotations
import json
from pathlib import Path

BASE = Path('/mnt/data')


def load():
    return json.loads((BASE / 'stage1_baseline_accepted_band_widening_audit_v107_analysis.json').read_text())


def test_v107_analysis_exists():
    assert (BASE / 'stage1_baseline_accepted_band_widening_audit_v107_analysis.json').exists()


def test_v107_band_widened():
    data = load()
    summary = data['accepted_band_widening_audit']['summary']
    assert summary['accepted_band_width'] == 0.10
    assert summary['width_delta_vs_v105'] == 0.04


def test_v107_edges_accepted():
    data = load()
    variants = data['accepted_band_widening_audit']['variants']
    by_shift = {round(v['scenario']['competition_shift'], 2): v['result'] for v in variants}
    assert by_shift[0.22]['accepted'] is True
    assert by_shift[0.32]['accepted'] is True


def test_v107_outer_edges_fail():
    data = load()
    variants = data['accepted_band_widening_audit']['variants']
    by_shift = {round(v['scenario']['competition_shift'], 2): v['result'] for v in variants}
    assert by_shift[0.20]['accepted'] is False
    assert by_shift[0.34]['accepted'] is False


def test_v107_semantic_clean_inside_band():
    data = load()
    accepted = [v for v in data['accepted_band_widening_audit']['variants'] if v['result']['accepted']]
    assert all(v['result']['semantic_error_ratio'] == 0.0 for v in accepted)


def test_v107_next_step_present():
    data = load()
    assert 'v108' in data['next_default_step']
