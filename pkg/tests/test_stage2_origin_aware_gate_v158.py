from __future__ import annotations

from cell_sphere_core.stage2.gate import apply_origin_gate, decide_origin_gate_action


def test_representation_rewrite_high_severity_holds_promotion() -> None:
    row = {
        'scale': 55,
        'seed': 'seed_7',
        'case': 'translation_x_neg',
        'classification': 'representation_rewrite_dominant',
        'severity_score': 0.92,
        'rationale': 'test case',
    }
    decision = decide_origin_gate_action(row)
    assert decision.gate_action == 'ledger_only_hold_promotion'
    assert decision.allow_stage2_promotion is False
    assert decision.require_placeholder_ledger is True
    assert decision.recommended_placeholder_key == 'origin_induced_representation_rewrite_placeholder'


def test_stable_under_origin_change_can_pass() -> None:
    row = {
        'scale': 384,
        'seed': 'seed_8',
        'case': 'translation_x_pos',
        'classification': 'stable_under_origin_change',
        'severity_score': 0.12,
        'rationale': 'test case',
    }
    decision = decide_origin_gate_action(row)
    assert decision.gate_action == 'allow_stage2_promotion'
    assert decision.allow_stage2_promotion is True
    assert decision.require_placeholder_ledger is False


def test_apply_origin_gate_matches_current_v157_shape() -> None:
    report = {
        'rows': [
            {
                'scale': 55,
                'seed': 'seed_7',
                'case': 'translation_x_neg',
                'classification': 'representation_rewrite_dominant',
                'severity_score': 0.92,
                'rationale': 'dominant rewrite',
            },
            {
                'scale': 384,
                'seed': 'seed_8',
                'case': 'translation_x_pos',
                'classification': 'representation_rewrite_dominant',
                'severity_score': 0.71,
                'rationale': 'dominant rewrite',
            },
        ]
    }
    gated = apply_origin_gate(report)
    assert gated['summary']['gate_action_counts'] == {'ledger_only_hold_promotion': 2}
    assert gated['summary']['allow_stage2_promotion_count'] == 0
    assert gated['summary']['require_placeholder_ledger_count'] == 2
