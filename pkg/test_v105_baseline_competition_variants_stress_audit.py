
from pathlib import Path
import json


def load():
    return json.loads(Path('/mnt/data/stage1_baseline_competition_variants_stress_audit_v105_analysis.json').read_text(encoding='utf-8'))


def test_v105_analysis_exists():
    assert Path('/mnt/data/stage1_baseline_competition_variants_stress_audit_v105_analysis.json').exists()


def test_local_robustness_summary_counts():
    d = load()
    s = d['nearby_competition_variants_stress_audit']['summary']
    assert s['accepted_count'] == 4
    assert s['rejected_count'] == 1
    assert s['accepted_variant_ids'] == ['CV0', 'CV1', 'CV2', 'CV3']


def test_local_band_boundaries():
    d = load()
    band = d['nearby_competition_variants_stress_audit']['local_robustness_band']
    assert band['accepted_competition_shift_range'] == [0.24, 0.3]
    assert band['first_rejected_competition_shift'] == 0.32
    assert band['is_one_point_accident'] is False


def test_support_exit_plateau_still_present():
    d = load()
    s = d['nearby_competition_variants_stress_audit']['summary']
    assert s['support_exit_plateau'] == [0.4, 0.6]


def test_reject_variant_returns_semantic_miss():
    d = load()
    variants = d['nearby_competition_variants_stress_audit']['variants']
    cv4 = [v for v in variants if v['scenario']['scenario_id'] == 'CV4'][0]
    assert cv4['branch_metrics']['accepted'] is False
    assert cv4['branch_metrics']['semantic_error_ratio'] == 0.2


def test_authoritative_reading_mentions_support_exit_bottleneck():
    d = load()
    assert 'support_exit remains the next bottleneck' in d['authoritative_reading']
