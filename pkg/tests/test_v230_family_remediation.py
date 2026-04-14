from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def _run_cases():
    sim = Stage2BranchSimulator()
    return {
        name: sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']
    }


def test_v230_family_remediation_is_hard_case_only():
    cases = _run_cases()
    assert cases['baseline']['family_remediation']['family_remediation_required'] is False
    assert cases['translation_x_pos']['family_remediation']['family_remediation_required'] is False
    assert cases['translation_x_neg_shell0_placeholder']['family_remediation']['family_remediation_required'] is True


def test_v230_family_remediation_closes_family_coverage():
    cases = _run_cases()
    hard = cases['translation_x_neg_shell0_placeholder']['family_remediation']
    assert hard['highlighted_families'] == ['T_k', 'O_k', 'P_k', 'R_k']
    assert hard['family_task_coverage'] == 1.0
    assert len(hard['family_task_slots']) >= 4


def test_v230_family_remediation_binds_critical_bottom_task_into_family_slots():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']['family_remediation']
    bindings = hard['critical_task_bindings']
    assert 'B_bottom' in bindings
    assert set(bindings['B_bottom']) == {'T_k', 'O_k'}
    assert hard['unbound_critical_tasks'] == []


def test_v230_family_remediation_sets_bounded_progress_readiness():
    hard = _run_cases()['translation_x_neg_shell0_placeholder']['family_remediation']
    projected = [slot for slot in hard['family_task_slots'] if slot['source'] == 'projected_required_axis']
    assert {slot['semantic_family'] for slot in projected} == {'P_k', 'R_k'}
    assert all(slot['execution_object'] == 'O031' for slot in hard['family_task_slots'])
    assert all(slot['execution_program'] == 'P029' for slot in hard['family_task_slots'])
    assert hard['execution_readiness'] == 'ready-for-bounded-progress-review'
