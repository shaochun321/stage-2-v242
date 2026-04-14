from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.parallel_historical_review import build_parallel_historical_review_suite
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def _run_cases():
    sim = Stage2BranchSimulator()
    return {
        name: sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']
    }


def test_v234_parallel_historical_review_covers_all_tracked_cases():
    cases = _run_cases()
    reviews = {name: item['parallel_historical_review'] for name, item in cases.items()}
    suite = build_parallel_historical_review_suite(reviews, build_historical_backtest())
    assert suite['tracked_case_count'] == 3
    assert suite['resolved_case_count'] == 2
    assert suite['active_case_count'] == 1
    assert suite['initial_backtest_coverage'] == 1.0
    assert suite['suite_state'] == 'all-major-issues-initially-backtested-and-organized'


def test_v234_parallel_historical_review_keeps_hard_case_parallel_and_protocol_shadowed():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']
    phr = hard['parallel_historical_review']
    rows = {row['issue_id']: row for row in phr['major_issue_rows']}
    assert phr['review_state'] == 'initial-backtest-organized-with-shadow-closeout'
    assert phr['serial_deep_dive_exception_required'] is False
    assert rows['translation_x_neg_shell0_placeholder_parallel_launch_surface']['status'] == 'active-governed'
    assert rows['translation_x_neg_shell0_placeholder_information_chain_shadow_closeout']['status'] == 'shadow-closeout'


def test_v234_parallel_historical_review_updates_parallel_minor_issues():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']
    residuals = {row['residual_id']: row['priority'] for row in hard['parallel_resolution_queue']}
    assert residuals['R096'] == 0.0
    assert residuals['R097'] == 0.0
    assert residuals['R098'] == 0.0
