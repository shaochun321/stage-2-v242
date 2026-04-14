from __future__ import annotations
import json
from pathlib import Path

BASE = Path('/mnt/data')


def load_data():
    return json.loads((BASE / 'stage1_baseline_window_consolidation_stress_audit_v102_analysis.json').read_text(encoding='utf-8'))


def test_v102_analysis_exists():
    assert (BASE / 'stage1_baseline_window_consolidation_stress_audit_v102_analysis.json').exists()


def test_v102_mild_scenarios_all_hold():
    data = load_data()
    assert data['stress_audit_summary']['mild_accept_count'] == data['stress_audit_summary']['mild_scenario_count'] == 5
    assert data['stress_audit_summary']['mild_min_stable_cover_windows'] >= 2


def test_v102_no_semantic_miss_in_mild():
    data = load_data()
    assert data['stress_audit_summary']['any_semantic_miss_in_mild'] is False


def test_v102_hard_wall_breaks_cover():
    data = load_data()
    assert data['stress_audit_summary']['hard_wall_accepted'] is False
    assert data['stress_audit_summary']['hard_wall_stable_cover_windows'] == 0
    assert data['stress_audit_summary']['hard_wall_phi_cover_ratio'] == 0.0


def test_v102_overall_acceptance_is_real_but_fragile():
    data = load_data()
    assert data['acceptance']['accepted'] is True
    assert data['stress_audit_summary']['window_consolidation_status'] == 'real_but_fragile'


def test_plain_language_guide_exists():
    assert (BASE / 'RESIDUAL_CLASSIFICATION_PLAIN_LANGUAGE_GUIDE_STAGE1_v102.md').exists()
