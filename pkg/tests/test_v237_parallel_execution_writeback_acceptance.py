from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.parallel_execution_wave_plan import build_parallel_execution_wave_suite
from cell_sphere_core.stage2.parallel_execution_writeback_acceptance import build_parallel_execution_writeback_acceptance_suite
from cell_sphere_core.stage2.parallel_historical_review import build_parallel_historical_review_suite
from cell_sphere_core.stage2.parallel_issue_routing import build_parallel_issue_routing_suite
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def _run_cases():
    sim = Stage2BranchSimulator()
    return {
        name: sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']
    }


def test_v237_parallel_execution_writeback_acceptance_suite_covers_all_tracked_cases():
    cases = _run_cases()
    reviews = {name: item['parallel_historical_review'] for name, item in cases.items()}
    routes = {name: item['parallel_issue_routing'] for name, item in cases.items()}
    waves = {name: item['parallel_execution_wave_plan'] for name, item in cases.items()}
    acceptances = {name: item['parallel_execution_writeback_acceptance'] for name, item in cases.items()}
    review_suite = build_parallel_historical_review_suite(reviews, build_historical_backtest())
    route_suite = build_parallel_issue_routing_suite(routes, review_suite)
    wave_suite = build_parallel_execution_wave_suite(waves, route_suite)
    acceptance_suite = build_parallel_execution_writeback_acceptance_suite(acceptances, wave_suite)
    assert acceptance_suite['tracked_case_count'] == 3
    assert acceptance_suite['accepted_case_count'] == 3
    assert acceptance_suite['active_writeback_case_count'] == 1
    assert acceptance_suite['archive_writeback_case_count'] == 2
    assert acceptance_suite['shadow_closeout_case_count'] == 1
    assert acceptance_suite['suite_writeback_coverage'] == 1.0
    assert acceptance_suite['suite_acceptance_coverage'] == 1.0
    assert acceptance_suite['suite_state'] == 'all-major-issues-writeback-accepted-for-parallel-execution'


def test_v237_parallel_execution_writeback_acceptance_closes_protocol_shadow_margin_and_accepts_waves():
    cases = _run_cases()
    hard = cases['translation_x_neg_shell0_placeholder']['parallel_execution_writeback_acceptance']
    base = cases['baseline']['parallel_execution_writeback_acceptance']
    xpos = cases['translation_x_pos']['parallel_execution_writeback_acceptance']

    assert hard['acceptance_state'] == 'parallel-writeback-accepted-with-shadow-closeout'
    assert hard['result_writeback_coverage'] == 1.0
    assert hard['acceptance_coverage'] == 1.0
    assert hard['can_accept_parallel_execution'] is True
    assert hard['protocol_shadow_margin_after_writeback'] == 0.0
    assert hard['protocol_shadow_closeout_complete'] is True
    assert hard['accepted_main_packet_ids'] == ['BEG_B_bottom', 'FDP_readout']
    assert hard['accepted_shadow_packet_ids'] == ['FDP_protocol']

    assert base['acceptance_state'] == 'archive-watch-writeback-only'
    assert xpos['acceptance_state'] == 'archive-watch-writeback-only'
    assert base['archive_writeback_count'] == 1
    assert xpos['archive_writeback_count'] == 1


def test_v237_parallel_execution_writeback_acceptance_updates_parallel_minor_issues():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']
    residuals = {row['residual_id']: row['priority'] for row in hard['parallel_resolution_queue']}
    assert residuals['R103'] == 0.0
    assert residuals['R105'] == 0.0
    assert residuals['R106'] == 0.0
    assert residuals['R107'] == 0.0
