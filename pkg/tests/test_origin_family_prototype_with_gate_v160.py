from __future__ import annotations

from cell_sphere_core.stage2.origin_family_gate_integration import integrate_gate_into_origin_family_report


V156_REPORT = {
    'suite': 'origin_family_prototype_v156',
    'config': {},
    'scales': {
        '55': {
            'seed_7': {
                'translation_x_pos': {'comparison': {}},
                'translation_x_neg': {'comparison': {}},
            }
        }
    }
}

GATE_REPORT = {
    'rows': [
        {
            'scale': 55,
            'seed': 'seed_7',
            'case': 'translation_x_pos',
            'classification': 'representation_rewrite_dominant',
            'severity_score': 0.25,
            'gate_action': 'allow_with_origin_warning',
            'allow_stage2_promotion': True,
            'require_placeholder_ledger': False,
            'require_manual_review': True,
            'recommended_placeholder_key': None,
            'rationale': 'warn',
        },
        {
            'scale': 55,
            'seed': 'seed_7',
            'case': 'translation_x_neg',
            'classification': 'representation_rewrite_dominant',
            'severity_score': 0.93,
            'gate_action': 'ledger_only_hold_promotion',
            'allow_stage2_promotion': False,
            'require_placeholder_ledger': True,
            'require_manual_review': False,
            'recommended_placeholder_key': 'origin_induced_representation_rewrite_placeholder',
            'rationale': 'hold',
        },
    ]
}


def test_integrates_origin_gate_into_origin_family_report() -> None:
    integrated = integrate_gate_into_origin_family_report(V156_REPORT, GATE_REPORT)
    summary = integrated['summary']
    assert summary['gate_action_counts']['allow_with_origin_warning'] == 1
    assert summary['gate_action_counts']['ledger_only_hold_promotion'] == 1
    assert 'n55/seed_7/translation_x_neg' in summary['held_cases']
    assert integrated['scales']['55']['seed_7']['translation_x_pos']['origin_gate']['require_manual_review'] is True
