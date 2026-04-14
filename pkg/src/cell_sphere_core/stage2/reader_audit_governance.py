from __future__ import annotations

from copy import deepcopy
from typing import Any, Dict

from .object_tags import build_boundary_register_for_case
from .registries import load_reader_audit_registry


def _case_name(stimulus_name: str) -> str:
    if stimulus_name.startswith('translation_x_neg'):
        return 'translation_x_neg'
    if stimulus_name.startswith('translation_x_pos'):
        return 'translation_x_pos'
    return 'baseline'


def build_reader_snapshot(stimulus_name: str, metrics: Dict[str, float], semantic: Dict[str, Any]) -> Dict[str, Any]:
    case_name = _case_name(stimulus_name)
    register = build_boundary_register_for_case(case_name)
    return {
        'stimulus_name': stimulus_name,
        'case_name': case_name,
        'object_boundary_register': register,
        'reader_surface': {
            'classification_margin': round(float(metrics.get('classification_margin', 0.0)), 6),
            'observability_capture': round(float(metrics.get('observability_capture', 0.0)), 6),
            'semantic_confidence': round(float(semantic.get('semantic_confidence', 0.0)), 6),
            'transport_coherence': round(float(metrics.get('transport_coherence', 0.0)), 6),
        },
    }


def build_audit_snapshot(metrics: Dict[str, float], tk_exception: Dict[str, Any]) -> Dict[str, Any]:
    reg = load_reader_audit_registry()
    audit_contract = reg['audit_contract']
    shell_stress = float(metrics.get('shell_stress', 0.0))
    tk_pressure = float(tk_exception.get('exception_pressure', metrics.get('tk_exception_pressure', 0.0)))
    holds = []
    if shell_stress >= float(audit_contract['shell_stress_hold_threshold']):
        holds.append('shell_stress_hold')
    if tk_pressure >= float(audit_contract['tk_exception_hold_threshold']):
        holds.append('tk_exception_hold')
    return {
        'shell_stress': round(shell_stress, 6),
        'tk_exception_pressure': round(tk_pressure, 6),
        'holds': holds,
        'promotion_mode': audit_contract['promotion_mode'],
    }


def govern_stage2(
    stimulus_name: str,
    metrics: Dict[str, float],
    semantic: Dict[str, Any],
    meta_neural: Dict[str, Any],
    tk_exception: Dict[str, Any],
    queue: list[Dict[str, Any]] | None = None,
) -> Dict[str, Any]:
    reg = load_reader_audit_registry()
    reader_contract = reg['reader_contract']
    reader_snapshot = build_reader_snapshot(stimulus_name, metrics, semantic)
    audit_snapshot = build_audit_snapshot(metrics, tk_exception)

    reader_cleared = (
        float(metrics.get('classification_margin', 0.0)) >= float(reader_contract['classification_margin_floor'])
        and float(metrics.get('observability_capture', 0.0)) >= float(reader_contract['observability_capture_floor'])
        and float(semantic.get('semantic_confidence', 0.0)) >= float(reader_contract['semantic_confidence_floor'])
        and float(metrics.get('transport_coherence', 0.0)) >= float(reader_contract['transport_floor_for_export'])
    )
    promotion_allowed = reader_cleared and not audit_snapshot['holds']

    governed_semantic = deepcopy(semantic)
    governed_semantic['reader_cleared'] = bool(reader_cleared)
    governed_semantic['audit_holds'] = audit_snapshot['holds']
    governed_semantic['governance_projection'] = (
        'reader-cleared' if promotion_allowed else 'exception-held' if 'tk_exception_hold' in audit_snapshot['holds'] else 'audit-held'
    )
    if not promotion_allowed:
        governed_semantic['semantic_confidence'] = round(min(float(governed_semantic.get('semantic_confidence', 0.0)), 0.74), 6)

    governed_meta = deepcopy(meta_neural)
    governed_meta['carrier_authority'] = reg['stage2_subordination']['carrier_authority']
    governed_meta['independent_promotion_allowed'] = reg['stage2_subordination']['independent_promotion_allowed']
    governed_meta['reader_contract_satisfied'] = bool(reader_cleared)
    governed_meta['audit_contract_satisfied'] = not audit_snapshot['holds']
    governed_meta['promotion_allowed'] = bool(promotion_allowed)
    governed_meta['governance_projection'] = governed_semantic['governance_projection']
    if not promotion_allowed:
        target = float(governed_meta['unit_information_target']['effective_target'])
        governed_meta['export_capacity'] = round(min(float(governed_meta['total_information_capacity']), target), 6)
        governed_meta['mirror_export_cap'] = round(min(float(governed_meta.get('mirror_pool_load_ratio', 0.0)), 0.72), 6)
    else:
        governed_meta['export_capacity'] = round(float(governed_meta['total_information_capacity']), 6)
        governed_meta['mirror_export_cap'] = round(float(governed_meta.get('mirror_pool_load_ratio', 0.0)), 6)

    queue = queue or []
    governance_residuals = [row for row in queue if row['residual_id'] in {'R015', 'R016', 'R017'} and row['priority'] > 0]
    return {
        'reader_snapshot': reader_snapshot,
        'audit_snapshot': audit_snapshot,
        'reader_contract': reader_contract,
        'audit_contract': reg['audit_contract'],
        'stage2_subordination': reg['stage2_subordination'],
        'governed_semantic_projection': governed_semantic,
        'governed_meta_neural_system': governed_meta,
        'promotion_allowed': promotion_allowed,
        'governance_residuals': governance_residuals,
        'information_chain_binding': reg['stage2_subordination'].get('information_chain_binding', False),
        'operation_mode': 'reader_audit_primary_stage2_subordinate',
    }
