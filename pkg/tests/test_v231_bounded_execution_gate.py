from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def _run_cases():
    sim = Stage2BranchSimulator()
    return {
        name: sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']
    }


def test_v231_bounded_execution_gate_is_hard_case_only():
    cases = _run_cases()
    assert cases['baseline']['bounded_execution_gate']['execution_gate_required'] is False
    assert cases['translation_x_pos']['bounded_execution_gate']['execution_gate_required'] is False
    assert cases['translation_x_neg_shell0_placeholder']['bounded_execution_gate']['execution_gate_required'] is True


def test_v231_bounded_execution_gate_opens_bottom_packet_without_losing_information_chain_followups():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']['bounded_execution_gate']
    assert hard['can_start_bounded_execution'] is True
    assert hard['gate_state'] == 'partial-start-allowed-with-followup-gaps'
    assert [packet['task_id'] for packet in hard['critical_task_execution_packets']] == ['B_bottom']
    assert [item['axis'] for item in hard['information_chain_followups']] == ['readout', 'protocol']


def test_v231_bounded_execution_gate_surfaces_axis_projection_gap_for_protocol():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']['bounded_execution_gate']
    projection = {item['axis']: item for item in hard['axis_contract_projection']}
    assert projection['bottom']['axis_state'] == 'task-bound'
    assert projection['readout']['axis_state'] == 'slot-bound-without-explicit-task'
    assert projection['protocol']['axis_state'] == 'unbound'
    assert hard['task_bound_axis_coverage'] == 0.333333
    assert hard['execution_contract_axis_coverage'] == 0.666667


def test_v231_bounded_execution_gate_closes_readiness_blur_with_explicit_evidence_and_exit_rules():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']
    gate = hard['bounded_execution_gate']
    residuals = {row['residual_id']: row['priority'] for row in hard['parallel_resolution_queue']}
    assert gate['critical_task_execution_packets'][0]['packet_state'] == 'ready-for-bounded-execution'
    assert gate['required_evidence']
    assert gate['exit_criteria']
    assert residuals['R086'] == 0.0
    assert residuals['R087'] == 0.0
    assert residuals['R088'] == 0.0
    assert residuals['R089'] == 0.0
