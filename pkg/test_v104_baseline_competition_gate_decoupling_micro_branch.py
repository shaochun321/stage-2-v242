import json
from pathlib import Path
from reader_baseline_competition_gate_decoupling_v104 import v103_hard_wall_metrics, v104_hard_wall_metrics, delta_vs_v103, acceptance_rule


def test_v104_analysis_exists():
    assert Path('/mnt/data/stage1_baseline_competition_gate_decoupling_micro_branch_v104_analysis.json').exists()


def test_v104_hard_wall_metrics_improve_vs_v103():
    prev = v103_hard_wall_metrics()
    cur = v104_hard_wall_metrics()
    assert cur.phi_cover_ratio > prev.phi_cover_ratio
    assert cur.semantic_error_ratio < prev.semantic_error_ratio
    assert cur.stable_cover_windows > prev.stable_cover_windows


def test_v104_delta_values():
    d = delta_vs_v103()
    assert d['phi_cover_ratio_delta'] == 0.2
    assert d['semantic_error_ratio_delta'] == -0.2
    assert d['support_exit_ratio_delta'] == 0.0
    assert d['stable_cover_windows_delta'] == 1


def test_v104_acceptance_rule_true():
    assert acceptance_rule(v104_hard_wall_metrics()) is True


def test_v103_acceptance_rule_false():
    assert acceptance_rule(v103_hard_wall_metrics()) is False


def test_v104_json_matches_module():
    data = json.loads(Path('/mnt/data/stage1_baseline_competition_gate_decoupling_micro_branch_v104_analysis.json').read_text())
    branch = data['baseline_competition_gate_decoupling_micro_branch']['hard_wall_trace'][0]['branch_metrics']
    cur = v104_hard_wall_metrics()
    assert branch['phi_cover_ratio'] == cur.phi_cover_ratio
    assert branch['semantic_error_ratio'] == cur.semantic_error_ratio
    assert branch['support_exit_ratio'] == cur.support_exit_ratio
    assert branch['stable_cover_windows'] == cur.stable_cover_windows
