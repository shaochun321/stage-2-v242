from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.parallel_historical_review import build_parallel_historical_review_suite
from cell_sphere_core.stage2.parallel_issue_routing import build_parallel_issue_routing_suite
from cell_sphere_core.stage2.parallel_execution_wave_plan import build_parallel_execution_wave_suite
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def _run_cases():
    sim = Stage2BranchSimulator()
    return {
        name: sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']
    }


def test_v236_parallel_execution_wave_suite_covers_all_tracked_cases():
    cases = _run_cases()
    reviews = {name: item['parallel_historical_review'] for name, item in cases.items()}
    routes = {name: item['parallel_issue_routing'] for name, item in cases.items()}
    plans = {name: item['parallel_execution_wave_plan'] for name, item in cases.items()}
    review_suite = build_parallel_historical_review_suite(reviews, build_historical_backtest())
    route_suite = build_parallel_issue_routing_suite(routes, review_suite)
    wave_suite = build_parallel_execution_wave_suite(plans, route_suite)
    assert wave_suite['tracked_case_count'] == 3
    assert wave_suite['wave_planned_case_count'] == 3
    assert wave_suite['active_wave_case_count'] == 1
    assert wave_suite['archive_watch_case_count'] == 2
    assert wave_suite['shadow_maintenance_case_count'] == 1
    assert wave_suite['suite_wave_plan_coverage'] == 1.0
    assert wave_suite['suite_state'] == 'all-major-issues-wave-planned-for-parallel-handling'


def test_v236_parallel_execution_wave_plan_keeps_hard_case_parallel_and_other_tasks_governed():
    cases = _run_cases()
    hard = cases['translation_x_neg_shell0_placeholder']['parallel_execution_wave_plan']
    base = cases['baseline']['parallel_execution_wave_plan']
    xpos = cases['translation_x_pos']['parallel_execution_wave_plan']
    groups = {group['group_type']: [] for group in hard['wave_groups']}
    for group in hard['wave_groups']:
        groups.setdefault(group['group_type'], []).append(group)

    assert hard['wave_state'] == 'parallel-waves-planned-with-shadow-maintenance'
    assert hard['parallel_wave_plan_coverage'] == 1.0
    assert hard['main_startable_wave_coverage'] == 1.0
    assert hard['shadow_governance_coverage'] == 1.0
    assert hard['active_parallel_issue_pressure_decomposed'] is True
    assert hard['can_execute_parallel_waves'] is True
    assert hard['serial_deep_dive_forbidden'] is True
    assert hard['serial_deep_dive_exception_required'] is False
    assert [g['packet_ids'] for g in groups['main_execution_group']] == [['BEG_B_bottom'], ['FDP_readout']]
    assert [g['packet_ids'] for g in groups['shadow_maintenance_group']] == [['FDP_protocol']]

    assert base['wave_state'] == 'archive-watch-only'
    assert xpos['wave_state'] == 'archive-watch-only'
    assert base['archive_watch_count'] == 1
    assert xpos['archive_watch_count'] == 1


def test_v236_parallel_execution_wave_plan_updates_parallel_minor_issues():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']
    residuals = {row['residual_id']: row['priority'] for row in hard['parallel_resolution_queue']}
    assert residuals['R100'] == 0.0
    assert residuals['R102'] == 0.0
    assert residuals['R103'] == 0.0
    assert residuals['R104'] == 0.0
