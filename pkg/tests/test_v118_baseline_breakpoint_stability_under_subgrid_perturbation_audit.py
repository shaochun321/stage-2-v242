from __future__ import annotations
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
if not (BASE / 'stage1_baseline_breakpoint_stability_under_subgrid_perturbation_audit_v118_analysis.json').exists():
    BASE = BASE.parent
    if not (BASE / 'stage1_baseline_breakpoint_stability_under_subgrid_perturbation_audit_v118_analysis.json').exists():
        BASE = Path('/mnt/data')

def load():
    return json.loads((BASE / 'stage1_baseline_breakpoint_stability_under_subgrid_perturbation_audit_v118_analysis.json').read_text())

def test_analysis_exists():
    assert (BASE / 'stage1_baseline_breakpoint_stability_under_subgrid_perturbation_audit_v118_analysis.json').exists()

def test_left_unique_argmax():
    data = load()
    assert data['breakpoint_stability_under_subgrid_perturbation_audit']['left_unique_argmax_x'] == 0.26

def test_right_unique_argmax():
    data = load()
    assert data['breakpoint_stability_under_subgrid_perturbation_audit']['right_unique_argmax_x'] == 0.28

def test_jump_margins_positive():
    data = load()
    audit = data['breakpoint_stability_under_subgrid_perturbation_audit']
    assert audit['left_unique_margin'] > 0
    assert audit['right_unique_margin'] > 0

def test_authoritative_phrase():
    data = load()
    assert 'unique maximizer exactly at x=0.26 and x=0.28' in data['authoritative_reading']

def test_stage2_closed():
    data = load()
    assert data['lineage']['stage2'] == 'closed'
