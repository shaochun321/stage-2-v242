from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.historical_priority_focus import build_historical_priority_focus
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def test_v226_prioritizes_historical_backtest_over_subject_deepening():
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['translation_x_neg_shell0_placeholder'], steps=4, stimulus_name='translation_x_neg_shell0_placeholder')
    historical = build_historical_backtest(sim)
    focus = build_historical_priority_focus(
        historical,
        result['information_chain_alignment'],
        result['trajectory_release_binding'],
        result['trajectory_subject_formalization'],
    )
    assert focus['status']['prioritize_historical_problems'] is True
    assert focus['status']['subject_record_mode'] == 'maintenance_only'
    assert 'bottom' in focus['status']['required_backfill_axes_from_history']


def test_v226_baseline_still_reports_history_first_but_keeps_subject_maintenance_only_globally():
    sim = Stage2BranchSimulator()
    result = sim.run(sample_stimuli()['baseline'], steps=4, stimulus_name='baseline')
    historical = build_historical_backtest(sim)
    focus = build_historical_priority_focus(
        historical,
        result['information_chain_alignment'],
        result['trajectory_release_binding'],
        result['trajectory_subject_formalization'],
    )
    assert focus['status']['subject_record_mode'] == 'maintenance_only'
    assert focus['status']['active_historical_case_count'] >= 1
