from cell_sphere_core.stage2.object_tags import build_boundary_register_for_case, annotate_gate_result_with_object_tags
from cell_sphere_core.stage2.gate import apply_origin_gate
from cell_sphere_core.stage2.gate_integration import integrate_gate_into_stage2_results


def test_boundary_register_marks_translation_x_neg_as_origin_sensitive_boundary():
    register = build_boundary_register_for_case('translation_x_neg')
    assert register['origin_sensitive_count'] >= 1
    assert register['layer_counts']['audit_adjudicated'] >= 1


def test_annotated_gate_result_contains_boundary_register():
    annotated = annotate_gate_result_with_object_tags('translation_x_neg_shell0_placeholder', {
        'gate_action': 'ledger_only_hold_promotion',
        'allow_stage2_promotion': False,
        'require_placeholder_ledger': True,
        'require_manual_review': False,
        'recommended_placeholder_key': 'origin_induced_representation_rewrite_placeholder',
        'provenance': 'test',
        'supporting_rows': [],
    })
    assert 'object_boundary_register' in annotated
    assert annotated['object_boundary_register']['case'] == 'translation_x_neg'


def test_gate_integration_propagates_tagged_register():
    gate_report = apply_origin_gate({
        'rows': [{
            'scale': 55,
            'seed': 'seed_7',
            'case': 'translation_x_neg',
            'classification': 'representation_rewrite_dominant',
            'severity_score': 0.9,
            'rationale': 'test',
        }]
    })
    integrated = integrate_gate_into_stage2_results({
        'translation_x_neg_shell0_placeholder': {'readout_class': 'translation'}
    }, gate_report)
    payload = integrated['results']['translation_x_neg_shell0_placeholder']['origin_gate']
    assert payload['object_boundary_register']['case'] == 'translation_x_neg'
    assert payload['gate_action'] == 'ledger_only_hold_promotion'
