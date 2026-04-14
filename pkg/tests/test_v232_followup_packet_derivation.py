from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def _run_cases():
    sim = Stage2BranchSimulator()
    return {
        name: sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']
    }


def test_v232_followup_packet_derivation_is_hard_case_only():
    cases = _run_cases()
    assert cases['baseline']['followup_packet_derivation']['packet_derivation_required'] is False
    assert cases['translation_x_pos']['followup_packet_derivation']['packet_derivation_required'] is False
    assert cases['translation_x_neg_shell0_placeholder']['followup_packet_derivation']['packet_derivation_required'] is True


def test_v232_followup_packet_derivation_packetizes_readout_and_protocol_without_losing_sources():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']['followup_packet_derivation']
    packets = {packet['axis']: packet for packet in hard['derived_followup_packets']}
    assert set(packets) == {'readout', 'protocol'}
    assert packets['readout']['packet_state'] == 'ready-from-family-projected-slot'
    assert packets['readout']['can_start'] is True
    assert packets['protocol']['packet_state'] == 'evidence-closeout-before-full-start'
    assert packets['protocol']['can_start'] is False
    assert hard['information_chain_link_preserved'] is True


def test_v232_followup_packet_derivation_closes_contract_gap_and_hands_startability_gap_forward():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']
    fp = hard['followup_packet_derivation']
    residuals = {row['residual_id']: row['priority'] for row in hard['parallel_resolution_queue']}
    assert fp['packetized_axis_coverage'] == 1.0
    assert fp['startable_axis_coverage'] == 0.666667
    assert fp['packet_board_state'] == 'full-axis-packetized-with-light-closeout'
    assert residuals['R087'] == 0.0
    assert residuals['R088'] == 0.0
    assert residuals['R090'] == 0.0
    assert residuals['R091'] == 0.0
    assert residuals['R095'] == 0.0
    assert residuals['R092'] == 0.0
