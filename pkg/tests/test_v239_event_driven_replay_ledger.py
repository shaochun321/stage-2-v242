from cell_sphere_core.stage2.event_driven_replay_ledger import build_event_driven_replay_ledger_suite
from cell_sphere_core.stage2.governed_case_record_archive import build_governed_case_record_archive_suite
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


def test_v239_event_driven_replay_ledger_suite_covers_all_tracked_cases():
    cases = _run_cases()
    reviews = {name: item['parallel_historical_review'] for name, item in cases.items()}
    routes = {name: item['parallel_issue_routing'] for name, item in cases.items()}
    waves = {name: item['parallel_execution_wave_plan'] for name, item in cases.items()}
    acceptances = {name: item['parallel_execution_writeback_acceptance'] for name, item in cases.items()}
    records = {name: item['governed_case_record_archive'] for name, item in cases.items()}
    ledgers = {name: item['event_driven_replay_ledger'] for name, item in cases.items()}
    sim = Stage2BranchSimulator()
    review_suite = build_parallel_historical_review_suite(reviews, build_historical_backtest(sim))
    route_suite = build_parallel_issue_routing_suite(routes, review_suite)
    wave_suite = build_parallel_execution_wave_suite(waves, route_suite)
    acceptance_suite = build_parallel_execution_writeback_acceptance_suite(acceptances, wave_suite)
    record_suite = build_governed_case_record_archive_suite(records, acceptance_suite)
    ledger_suite = build_event_driven_replay_ledger_suite(ledgers, record_suite)
    assert ledger_suite['tracked_case_count'] == 3
    assert ledger_suite['event_ledgered_case_count'] == 3
    assert ledger_suite['replay_stable_case_count'] == 3
    assert ledger_suite['active_replay_checked_case_count'] == 1
    assert ledger_suite['archive_event_case_count'] == 2
    assert ledger_suite['reopened_case_count'] == 0
    assert ledger_suite['coupling_event_case_count'] == 0
    assert ledger_suite['suite_event_coverage'] == 1.0
    assert ledger_suite['suite_replay_stability'] == 1.0
    assert ledger_suite['suite_state'] == 'all-major-issues-event-ledgered-and-replay-stable'


def test_v239_event_driven_replay_ledger_keeps_hard_case_stable_without_reopening_main_wave():
    cases = _run_cases()
    hard = cases['translation_x_neg_shell0_placeholder']['event_driven_replay_ledger']
    base = cases['baseline']['event_driven_replay_ledger']
    xpos = cases['translation_x_pos']['event_driven_replay_ledger']

    assert hard['ledger_state'] == 'event-driven-ledgered-and-replay-stable'
    assert hard['event_record_coverage'] == 1.0
    assert hard['replay_stability_score'] == 1.0
    assert hard['closeout_replay_check_complete'] is True
    assert hard['replay_open_required'] is False
    assert hard['new_coupling_evidence_count'] == 0
    assert hard['event_ledger']['accepted_main_packet_ids'] == ['BEG_B_bottom', 'FDP_readout']
    assert hard['event_ledger']['accepted_shadow_packet_ids'] == ['FDP_protocol']
    event_types = [event['event_type'] for event in hard['event_ledger']['events']]
    assert 'closeout_replay_check' in event_types
    assert 'governed_record_published' in event_types
    assert base['ledger_state'] == 'archive-watch-event-ledgered'
    assert xpos['ledger_state'] == 'archive-watch-event-ledgered'


def test_v239_event_driven_replay_ledger_updates_parallel_minor_issues():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']
    residuals = {row['residual_id']: row['priority'] for row in hard['parallel_resolution_queue']}
    assert residuals['R112'] == 0.0
    assert residuals['R113'] == 0.0
    assert residuals['R114'] == 0.0
    assert residuals['R115'] == 0.0
