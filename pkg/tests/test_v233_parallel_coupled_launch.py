from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def _run_cases():
    sim = Stage2BranchSimulator()
    return {
        name: sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']
    }


def test_v233_parallel_coupled_launch_is_hard_case_only():
    cases = _run_cases()
    assert cases['baseline']['parallel_coupled_launch']['parallel_coupling_required'] is False
    assert cases['translation_x_pos']['parallel_coupled_launch']['parallel_coupling_required'] is False
    assert cases['translation_x_neg_shell0_placeholder']['parallel_coupled_launch']['parallel_coupling_required'] is True


def test_v233_parallel_coupled_launch_starts_bottom_and_readout_without_serial_protocol_dig():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']['parallel_coupled_launch']
    assert hard['can_launch_parallel_coupling'] is True
    assert hard['serial_deep_dive_forbidden'] is True
    assert hard['serial_deep_dive_exception_required'] is False
    main_group = {g['group_id']: g for g in hard['coupled_launch_groups']}['PCL_main']
    assert set(main_group['packet_ids']) == {'BEG_B_bottom', 'FDP_readout'}
    shadow_group = {g['group_id']: g for g in hard['coupled_launch_groups']}['PCL_shadow']
    assert shadow_group['packet_ids'] == ['FDP_protocol']


def test_v233_parallel_coupled_launch_closes_startability_gap_and_keeps_shadow_drag_visible():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']
    pcl = hard['parallel_coupled_launch']
    residuals = {row['residual_id']: row['priority'] for row in hard['parallel_resolution_queue']}
    assert pcl['coupling_state'] == 'parallel-coupling-ready-with-shadow-closeout'
    assert pcl['parallel_ready_axis_coverage'] == 0.666667
    assert pcl['governed_axis_coverage'] == 1.0
    assert residuals['R090'] == 0.0
    assert residuals['R091'] == 0.0
    assert residuals['R093'] == 0.0
    assert residuals['R094'] == 0.0
    assert residuals['R095'] == 0.0
