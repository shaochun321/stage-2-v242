import json
from pathlib import Path
from reader_baseline_semantic_separator_tightening_v103 import build_trace, summarize_trace


def test_trace_builds_five_scenarios():
    trace = build_trace()
    assert len(trace) == 5


def test_mild_scenarios_remain_accepted():
    trace = build_trace()
    mild = [x for x in trace if x['scenario']['scenario_id'] != 'S5']
    assert all(x['summary']['accepted'] for x in mild)
    assert all(x['summary']['stable_cover_windows'] == 2 for x in mild)


def test_hard_wall_is_partially_rescued_but_not_accepted():
    trace = build_trace()
    hard = next(x for x in trace if x['scenario']['scenario_id'] == 'S5')
    assert hard['summary']['phi_cover_ratio'] == 0.2
    assert hard['summary']['semantic_error_ratio'] == 0.2
    assert hard['summary']['support_exit_ratio'] == 0.6
    assert hard['summary']['stable_cover_windows'] == 1
    assert hard['summary']['accepted'] is False


def test_summary_matches_expected():
    summary = summarize_trace(build_trace())
    assert summary['mild_scenarios_accepted'] == '4 / 4'
    assert summary['hard_wall_phi_cover_ratio'] == 0.2


def test_analysis_file_matches_trace():
    data = json.loads(Path('/mnt/data/stage1_baseline_semantic_separator_tightening_branch_v103_analysis.json').read_text())
    assert data['baseline_semantic_separator_tightening_branch']['hard_wall_delta_vs_v102']['semantic_error_ratio_delta'] == -0.2


def test_case_example_atlas_contains_eight_examples():
    examples = json.loads(Path('/mnt/data/RESIDUAL_CLASSIFICATION_CASE_EXAMPLES_STAGE1_v103.json').read_text())
    assert len(examples) == 8
