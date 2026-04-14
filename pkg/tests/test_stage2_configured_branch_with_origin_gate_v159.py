from __future__ import annotations

from cell_sphere_core.stage2.gate_integration import normalize_stage2_stimulus_to_case, integrate_gate_for_stimulus, integrate_gate_into_stage2_results


GATE_REPORT = {
    'rows': [
        {
            'scale': 55,
            'seed': 'seed_7',
            'case': 'translation_x_neg',
            'classification': 'representation_rewrite_dominant',
            'severity_score': 0.92,
            'gate_action': 'ledger_only_hold_promotion',
            'allow_stage2_promotion': False,
            'require_placeholder_ledger': True,
            'require_manual_review': False,
            'recommended_placeholder_key': 'origin_induced_representation_rewrite_placeholder',
            'rationale': 'hold',
        },
        {
            'scale': 384,
            'seed': 'seed_8',
            'case': 'translation_x_pos',
            'classification': 'representation_rewrite_dominant',
            'severity_score': 0.35,
            'gate_action': 'allow_with_origin_warning',
            'allow_stage2_promotion': True,
            'require_placeholder_ledger': False,
            'require_manual_review': True,
            'recommended_placeholder_key': None,
            'rationale': 'warn',
        },
    ]
}


def test_normalize_stage2_stimulus_to_case() -> None:
    assert normalize_stage2_stimulus_to_case('translation_x_neg_shell0_placeholder') == 'translation_x_neg'
    assert normalize_stage2_stimulus_to_case('translation_x_pos') == 'translation_x_pos'
    assert normalize_stage2_stimulus_to_case('baseline') == 'baseline'


def test_integrate_gate_for_negative_placeholder() -> None:
    decision = integrate_gate_for_stimulus('translation_x_neg_shell0_placeholder', GATE_REPORT)
    assert decision.gate_action == 'ledger_only_hold_promotion'
    assert decision.allow_stage2_promotion is False
    assert decision.require_placeholder_ledger is True
    assert decision.recommended_placeholder_key == 'origin_induced_representation_rewrite_placeholder'


def test_integrate_gate_for_positive_warning() -> None:
    decision = integrate_gate_for_stimulus('translation_x_pos', GATE_REPORT)
    assert decision.gate_action == 'allow_with_origin_warning'
    assert decision.allow_stage2_promotion is True
    assert decision.require_manual_review is True


def test_integrate_gate_into_stage2_results() -> None:
    results = {
        'baseline': {'cells': {}, 'ledger_events': []},
        'translation_x_pos': {'cells': {}, 'ledger_events': []},
        'translation_x_neg_shell0_placeholder': {'cells': {}, 'ledger_events': []},
    }
    integrated = integrate_gate_into_stage2_results(results, GATE_REPORT)
    summary = integrated['summary']
    assert summary['gate_action_counts']['allow_stage2_promotion'] == 1
    assert summary['gate_action_counts']['allow_with_origin_warning'] == 1
    assert summary['gate_action_counts']['ledger_only_hold_promotion'] == 1
    assert 'translation_x_neg_shell0_placeholder' in summary['held_stimuli']
