from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v229_historical_family_binding_focus_is_hard_case_only():
    sim = Stage2BranchSimulator()
    baseline = sim.run(sample_stimuli()['baseline'], steps=4, stimulus_name='baseline')
    trans = sim.run(sample_stimuli()['translation_x_pos'], steps=4, stimulus_name='translation_x_pos')
    hard = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')

    assert baseline['historical_family_binding']['historical_family_focus_required'] is False
    assert trans['historical_family_binding']['historical_family_focus_required'] is False
    assert hard['historical_family_binding']['historical_family_focus_required'] is True
    assert hard['historical_family_binding']['highlighted_families'] == ['T_k', 'O_k', 'P_k', 'R_k']
    assert hard['historical_family_binding']['remediation_items']
    assert hard['historical_family_binding']['issue_board_track']['track'] == 'historical_family_backfill'
