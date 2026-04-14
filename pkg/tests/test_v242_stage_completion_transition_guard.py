from cell_sphere_core.stage2.completion_handoff_operational_watch import build_completion_handoff_operational_watch_suite
from cell_sphere_core.stage2.event_driven_replay_ledger import build_event_driven_replay_ledger_suite
from cell_sphere_core.stage2.governed_case_record_archive import build_governed_case_record_archive_suite
from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.mainline_completion_robustness_validation import build_mainline_completion_robustness_validation_suite
from cell_sphere_core.stage2.parallel_execution_wave_plan import build_parallel_execution_wave_suite
from cell_sphere_core.stage2.parallel_execution_writeback_acceptance import build_parallel_execution_writeback_acceptance_suite
from cell_sphere_core.stage2.parallel_historical_review import build_parallel_historical_review_suite
from cell_sphere_core.stage2.parallel_issue_routing import build_parallel_issue_routing_suite
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.stage_completion_transition_guard import build_stage_completion_transition_guard_suite


def _run_cases():
    sim = Stage2BranchSimulator()
    return {
        name: sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']
    }


def test_v242_stage_completion_suite_seals_current_stage_before_deepening():
    cases = _run_cases()
    reviews = {name: item['parallel_historical_review'] for name, item in cases.items()}
    routes = {name: item['parallel_issue_routing'] for name, item in cases.items()}
    waves = {name: item['parallel_execution_wave_plan'] for name, item in cases.items()}
    acceptances = {name: item['parallel_execution_writeback_acceptance'] for name, item in cases.items()}
    records = {name: item['governed_case_record_archive'] for name, item in cases.items()}
    ledgers = {name: item['event_driven_replay_ledger'] for name, item in cases.items()}
    validations = {name: item['mainline_completion_robustness_validation'] for name, item in cases.items()}
    handoffs = {name: item['completion_handoff_operational_watch'] for name, item in cases.items()}
    guards = {name: item['stage_completion_transition_guard'] for name, item in cases.items()}
    sim = Stage2BranchSimulator()
    review_suite = build_parallel_historical_review_suite(reviews, build_historical_backtest(sim))
    route_suite = build_parallel_issue_routing_suite(routes, review_suite)
    wave_suite = build_parallel_execution_wave_suite(waves, route_suite)
    acceptance_suite = build_parallel_execution_writeback_acceptance_suite(acceptances, wave_suite)
    record_suite = build_governed_case_record_archive_suite(records, acceptance_suite)
    ledger_suite = build_event_driven_replay_ledger_suite(ledgers, record_suite)
    validation_suite = build_mainline_completion_robustness_validation_suite(validations, ledger_suite)
    handoff_suite = build_completion_handoff_operational_watch_suite(handoffs, validation_suite)
    guard_suite = build_stage_completion_transition_guard_suite(guards, handoff_suite)
    assert guard_suite['tracked_case_count'] == 3
    assert guard_suite['stage_complete_case_count'] == 3
    assert guard_suite['archive_stage_case_count'] == 2
    assert guard_suite['deepening_cut_ready_case_count'] == 1
    assert guard_suite['reopened_case_count'] == 0
    assert guard_suite['suite_stage_completion_coverage'] == 1.0
    assert guard_suite['suite_transition_guard_coverage'] == 1.0
    assert guard_suite['suite_state'] == 'current-stage-complete-shell0-deepening-next'


def test_v242_stage_completion_marks_hard_case_as_next_phase_boundary():
    cases = _run_cases()
    hard = cases['translation_x_neg_shell0_placeholder']['stage_completion_transition_guard']
    base = cases['baseline']['stage_completion_transition_guard']
    xpos = cases['translation_x_pos']['stage_completion_transition_guard']

    assert hard['transition_guard_state'] == 'stage-complete-shell0-deepening-guarded'
    assert hard['stage_complete'] is True
    assert hard['deepening_cut_ready'] is True
    assert hard['shell0_deepening_pending'] is True
    assert hard['mainline_reopen_required'] is False
    assert hard['accepted_main_packet_ids'] == ['BEG_B_bottom', 'FDP_readout']
    assert hard['accepted_shadow_packet_ids'] == ['FDP_protocol']
    assert hard['next_phase_recommendation']['phase'] == 'shell0-targeted-deepening'
    assert base['transition_guard_state'] == 'archive-watch-stage-sealed'
    assert xpos['transition_guard_state'] == 'archive-watch-stage-sealed'


def test_v242_stage_completion_updates_parallel_minor_issues():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']
    residuals = {row['residual_id']: row['priority'] for row in hard['parallel_resolution_queue']}
    assert residuals['R124'] == 0.0
    assert residuals['R125'] == 0.0
    assert residuals['R126'] == 0.0
    assert residuals['R127'] == 0.0
