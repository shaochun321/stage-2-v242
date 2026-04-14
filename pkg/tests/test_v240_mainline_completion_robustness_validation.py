from cell_sphere_core.stage2.event_driven_replay_ledger import build_event_driven_replay_ledger_suite
from cell_sphere_core.stage2.governed_case_record_archive import build_governed_case_record_archive_suite
from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.mainline_completion_robustness_validation import build_mainline_completion_robustness_validation_suite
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


def test_v240_mainline_completion_suite_covers_all_tracked_cases():
    cases = _run_cases()
    reviews = {name: item['parallel_historical_review'] for name, item in cases.items()}
    routes = {name: item['parallel_issue_routing'] for name, item in cases.items()}
    waves = {name: item['parallel_execution_wave_plan'] for name, item in cases.items()}
    acceptances = {name: item['parallel_execution_writeback_acceptance'] for name, item in cases.items()}
    records = {name: item['governed_case_record_archive'] for name, item in cases.items()}
    ledgers = {name: item['event_driven_replay_ledger'] for name, item in cases.items()}
    validations = {name: item['mainline_completion_robustness_validation'] for name, item in cases.items()}
    sim = Stage2BranchSimulator()
    review_suite = build_parallel_historical_review_suite(reviews, build_historical_backtest(sim))
    route_suite = build_parallel_issue_routing_suite(routes, review_suite)
    wave_suite = build_parallel_execution_wave_suite(waves, route_suite)
    acceptance_suite = build_parallel_execution_writeback_acceptance_suite(acceptances, wave_suite)
    record_suite = build_governed_case_record_archive_suite(records, acceptance_suite)
    ledger_suite = build_event_driven_replay_ledger_suite(ledgers, record_suite)
    validation_suite = build_mainline_completion_robustness_validation_suite(validations, ledger_suite)
    assert validation_suite['tracked_case_count'] == 3
    assert validation_suite['completed_case_count'] == 3
    assert validation_suite['robustness_validated_case_count'] == 3
    assert validation_suite['active_guardrail_case_count'] == 1
    assert validation_suite['archive_guardrail_case_count'] == 2
    assert validation_suite['reopened_case_count'] == 0
    assert validation_suite['suite_completion_coverage'] == 1.0
    assert validation_suite['suite_robustness_coverage'] == 1.0
    assert validation_suite['suite_modification_coverage'] == 1.0
    assert validation_suite['suite_state'] == 'all-major-issues-mainline-complete-and-robustness-validated'


def test_v240_mainline_completion_keeps_hard_case_complete_and_guarded():
    cases = _run_cases()
    hard = cases['translation_x_neg_shell0_placeholder']['mainline_completion_robustness_validation']
    base = cases['baseline']['mainline_completion_robustness_validation']
    xpos = cases['translation_x_pos']['mainline_completion_robustness_validation']

    assert hard['validation_state'] == 'mainline-complete-and-robustness-validated'
    assert hard['mainline_completion_score'] == 1.0
    assert hard['robustness_validation_coverage'] == 1.0
    assert hard['modification_patch_coverage'] == 1.0
    assert hard['mainline_completed'] is True
    assert hard['robustness_validated'] is True
    assert hard['mainline_reopen_required'] is False
    assert hard['accepted_main_packet_ids'] == ['BEG_B_bottom', 'FDP_readout']
    assert hard['accepted_shadow_packet_ids'] == ['FDP_protocol']
    assert hard['active_guardrail_count'] == 3
    assert base['validation_state'] == 'archive-watch-mainline-guarded'
    assert xpos['validation_state'] == 'archive-watch-mainline-guarded'


def test_v240_mainline_completion_updates_parallel_minor_issues():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']
    residuals = {row['residual_id']: row['priority'] for row in hard['parallel_resolution_queue']}
    assert residuals['R116'] == 0.0
    assert residuals['R117'] == 0.0
    assert residuals['R118'] == 0.0
    assert residuals['R119'] == 0.0
