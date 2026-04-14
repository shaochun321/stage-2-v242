from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v228_hard_case_projects_required_axes_into_family_focus():
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')
    binding = result['semantic_family_binding']
    assert binding['family_focus_required'] is True
    assert 'T_k' in binding['highlighted_families']
    assert 'P_k' in binding['highlighted_families']
    assert binding['issue_board_track']['track'] == 'semantic_family_binding_focus'


def test_v228_baseline_does_not_raise_family_focus_track():
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['baseline'], steps=4, stimulus_name='baseline')
    binding = result['semantic_family_binding']
    assert binding['family_focus_required'] is False
