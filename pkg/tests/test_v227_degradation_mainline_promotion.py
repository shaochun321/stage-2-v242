from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v227_temporarily_promotes_hard_degradation_issue_to_mainline():
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')
    promo = result['degradation_mainline_promotion']
    assert promo['temporary_mainline_promotion'] is True
    tracks = [row['track'] for row in result['construction_focus_guard']['primary_issue_board']]
    assert 'degradation_issue_temporary_mainline_promotion' in tracks


def test_v227_baseline_does_not_promote_degradation_issue():
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['baseline'], steps=4, stimulus_name='baseline')
    promo = result['degradation_mainline_promotion']
    assert promo['temporary_mainline_promotion'] is False
