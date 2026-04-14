from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.parallel_execution_wave_plan import build_parallel_execution_wave_suite
from cell_sphere_core.stage2.parallel_execution_writeback_acceptance import build_parallel_execution_writeback_acceptance_suite
from cell_sphere_core.stage2.parallel_historical_review import build_parallel_historical_review_suite
from cell_sphere_core.stage2.parallel_issue_routing import build_parallel_issue_routing_suite
from cell_sphere_core.stage2.governed_case_record_archive import build_governed_case_record_archive_suite
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def _run_cases():
    sim = Stage2BranchSimulator()
    return {
        name: sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']
    }


def test_v238_governed_case_record_archive_suite_covers_all_tracked_cases():
    cases = _run_cases()
    reviews = {name: item['parallel_historical_review'] for name, item in cases.items()}
    routes = {name: item['parallel_issue_routing'] for name, item in cases.items()}
    waves = {name: item['parallel_execution_wave_plan'] for name, item in cases.items()}
    acceptances = {name: item['parallel_execution_writeback_acceptance'] for name, item in cases.items()}
    records = {name: item['governed_case_record_archive'] for name, item in cases.items()}
    sim = Stage2BranchSimulator()
    review_suite = build_parallel_historical_review_suite(reviews, build_historical_backtest(sim))
    route_suite = build_parallel_issue_routing_suite(routes, review_suite)
    wave_suite = build_parallel_execution_wave_suite(waves, route_suite)
    acceptance_suite = build_parallel_execution_writeback_acceptance_suite(acceptances, wave_suite)
    record_suite = build_governed_case_record_archive_suite(records, acceptance_suite)
    assert record_suite['tracked_case_count'] == 3
    assert record_suite['recorded_case_count'] == 3
    assert record_suite['active_governed_record_count'] == 1
    assert record_suite['archive_record_count'] == 2
    assert record_suite['publishable_case_record_count'] == 3
    assert record_suite['ontology_promotion_forbidden_case_count'] == 3
    assert record_suite['suite_record_coverage'] == 1.0
    assert record_suite['suite_provenance_coverage'] == 1.0
    assert record_suite['suite_state'] == 'all-major-issues-consolidated-into-governed-case-records'


def test_v238_governed_case_record_archive_consolidates_hard_case_without_promoting_new_ontology():
    cases = _run_cases()
    hard = cases['translation_x_neg_shell0_placeholder']['governed_case_record_archive']
    base = cases['baseline']['governed_case_record_archive']
    xpos = cases['translation_x_pos']['governed_case_record_archive']

    assert hard['record_state'] == 'accepted-writeback-consolidated-into-governed-record'
    assert hard['governed_record_coverage'] == 1.0
    assert hard['provenance_record_coverage'] == 1.0
    assert hard['packet_acceptance_recorded'] is True
    assert hard['family_projection_recorded'] is True
    assert hard['information_chain_provenance_recorded'] is True
    assert hard['case_record_publishable'] is True
    assert hard['ontology_promotion_forbidden'] is True
    assert hard['case_record']['required_axes'] == ['bottom', 'readout', 'protocol']
    assert hard['case_record']['packet_acceptance']['accepted_main_packet_ids'] == ['BEG_B_bottom', 'FDP_readout']
    assert hard['case_record']['packet_acceptance']['accepted_shadow_packet_ids'] == ['FDP_protocol']
    assert hard['case_record']['evidence_path']['axis_family_projection']['bottom'] == ['O_k', 'T_k']
    assert hard['case_record']['evidence_path']['axis_family_projection']['readout'] == ['P_k', 'R_k']
    assert hard['case_record']['evidence_path']['axis_family_projection']['protocol'] == ['O_k', 'P_k']
    assert base['record_state'] == 'archive-watch-recorded'
    assert xpos['record_state'] == 'archive-watch-recorded'


def test_v238_governed_case_record_archive_updates_parallel_minor_issues():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']
    residuals = {row['residual_id']: row['priority'] for row in hard['parallel_resolution_queue']}
    assert residuals['R108'] == 0.0
    assert residuals['R109'] == 0.0
    assert residuals['R110'] == 0.0
    assert residuals['R111'] == 0.0
