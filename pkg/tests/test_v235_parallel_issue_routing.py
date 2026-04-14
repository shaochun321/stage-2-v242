from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.parallel_historical_review import build_parallel_historical_review_suite
from cell_sphere_core.stage2.parallel_issue_routing import build_parallel_issue_routing_suite
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def _run_cases():
    sim = Stage2BranchSimulator()
    return {
        name: sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']
    }


def test_v235_parallel_issue_routing_covers_all_tracked_cases():
    cases = _run_cases()
    reviews = {name: item['parallel_historical_review'] for name, item in cases.items()}
    routes = {name: item['parallel_issue_routing'] for name, item in cases.items()}
    review_suite = build_parallel_historical_review_suite(reviews, build_historical_backtest())
    route_suite = build_parallel_issue_routing_suite(routes, review_suite)
    assert route_suite['tracked_case_count'] == 3
    assert route_suite['routed_case_count'] == 3
    assert route_suite['active_routed_case_count'] == 1
    assert route_suite['archive_case_count'] == 2
    assert route_suite['suite_parallel_route_coverage'] == 1.0
    assert route_suite['suite_state'] == 'all-major-issues-routed-for-parallel-handling'


def test_v235_parallel_issue_routing_keeps_hard_case_parallel_and_shadow_governed():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']
    route = hard['parallel_issue_routing']
    group_types = {group['group_type']: group for group in route['route_groups']}
    assert route['route_state'] == 'active-hard-case-routed-with-shadow-governance'
    assert route['can_execute_parallel_problem_board'] is True
    assert route['serial_deep_dive_forbidden'] is True
    assert route['serial_deep_dive_exception_required'] is False
    assert route['shadow_route_governed'] is True
    assert route['parallel_issue_route_coverage'] == 1.0
    assert group_types['main_parallel_group']['packet_ids'] == ['BEG_B_bottom', 'FDP_readout']
    assert group_types['shadow_closeout_group']['packet_ids'] == ['FDP_protocol']


def test_v235_parallel_issue_routing_updates_parallel_minor_issues():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']
    residuals = {row['residual_id']: row['priority'] for row in hard['parallel_resolution_queue']}
    assert residuals['R095'] == 0.0
    assert residuals['R098'] == 0.0
    assert residuals['R099'] == 0.0
    assert residuals['R100'] == 0.0
    assert residuals['R101'] == 0.0
