from __future__ import annotations
import json
from pathlib import Path
BASE = Path('/mnt/data')

def load():
    return json.loads((BASE / 'stage1_baseline_support_exit_edge_shrink_audit_v108_analysis.json').read_text())

def test_v108_analysis_exists():
    assert (BASE / 'stage1_baseline_support_exit_edge_shrink_audit_v108_analysis.json').exists()

def test_v108_band_not_widened():
    data = load()
    summary = data['support_exit_edge_shrink_audit']['summary']
    assert summary['accepted_band_width'] == 0.10
    assert summary['band_widened_vs_v107'] is False

def test_v108_edges_densified():
    data = load()
    variants = data['support_exit_edge_shrink_audit']['variants']
    by_shift = {round(v['scenario']['competition_shift'], 2): v['result'] for v in variants}
    assert by_shift[0.22]['support_exit_ratio'] == 0.4
    assert by_shift[0.32]['support_exit_ratio'] == 0.4
    assert by_shift[0.22]['stable_cover_windows'] == 3
    assert by_shift[0.32]['stable_cover_windows'] == 3

def test_v108_outer_edges_fail():
    data = load()
    variants = data['support_exit_edge_shrink_audit']['variants']
    by_shift = {round(v['scenario']['competition_shift'], 2): v['result'] for v in variants}
    assert by_shift[0.20]['accepted'] is False
    assert by_shift[0.34]['accepted'] is False

def test_v108_semantic_clean_inside_band():
    data = load()
    accepted = [v for v in data['support_exit_edge_shrink_audit']['variants'] if v['result']['accepted']]
    assert all(v['result']['semantic_error_ratio'] == 0.0 for v in accepted)

def test_v108_next_step_present():
    data = load()
    assert 'v109' in data['next_default_step']
