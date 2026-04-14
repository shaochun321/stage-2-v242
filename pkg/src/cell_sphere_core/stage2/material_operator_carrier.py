from __future__ import annotations

from typing import Any, Dict


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def _scale_allocations(raw: Dict[str, float], allowed_budget: float) -> Dict[str, float]:
    total = sum(raw.values())
    if total <= 0.0:
        return {k: 0.0 for k in raw}
    if total <= allowed_budget:
        return {k: round(v, 6) for k, v in raw.items()}
    scale = allowed_budget / total
    return {k: round(v * scale, 6) for k, v in raw.items()}


def build_material_operator_carrier(
    metrics: Dict[str, float],
    meta_neural: Dict[str, Any],
    governance: Dict[str, Any],
    info_chain: Dict[str, Any] | None = None,
    backfill: Dict[str, Any] | None = None,
) -> Dict[str, Any]:
    reader_load = round(0.46 * float(metrics.get('observability_capture', 0.0)) + 0.24 * float(metrics.get('classification_margin', 0.0)), 6)
    audit_load = round(0.42 * float(metrics.get('shell_stress', 0.0)) + 0.36 * float(metrics.get('tk_exception_pressure', 0.0)), 6)
    protocol_load = round(0.52 * float(metrics.get('transport_coherence', 0.0)) + 0.18 * float(metrics.get('information_retention_ratio', 1.0)), 6)
    meta_capacity = float(meta_neural.get('total_information_capacity', 0.0))
    target = float(meta_neural.get('unit_information_target', {}).get('effective_target', 0.0))
    export_capacity = float(governance.get('governed_meta_neural_system', {}).get('export_capacity', meta_capacity))

    chain_factor = 1.0
    if info_chain:
        chain_factor = float(info_chain.get('alignment_score', 1.0))
    backfill_pressure = 0.0
    if backfill:
        backfill_pressure = float(backfill.get('backfill_strength', 0.0))

    raw = {
        'cell_operator': 0.45 * target + 0.30 * reader_load,
        'link_operator': 0.28 * target + 0.25 * protocol_load,
        'matrix_operator': 0.22 * target + 0.35 * audit_load,
        'mirror_operator': 0.18 * target + 0.18 * audit_load + 0.12 * reader_load,
    }
    # Keep stage-2 inside a governed budget while chain work is incomplete.
    allowed_budget = max(1e-6, min(export_capacity, target * (0.86 + 0.10 * chain_factor - 0.08 * backfill_pressure)))
    scaled = _scale_allocations(raw, allowed_budget)
    total_share = sum(scaled.values())

    overdelegation_risk = round(max(0.0, total_share - allowed_budget), 6)
    delegation_ratio = _clip01(total_share / max(allowed_budget, 1e-6))
    authority_ok = (
        governance.get('governed_meta_neural_system', {}).get('carrier_authority') == 'subordinate'
        and governance.get('governed_meta_neural_system', {}).get('independent_promotion_allowed') is False
    )
    alignment_score = _clip01((reader_load + protocol_load + max(0.0, 1.0 - audit_load) + max(0.0, 1.0 - delegation_ratio * 0.25)) / 4.0)
    projection = 'operator-disciplined'
    if overdelegation_risk > 0.02 or not authority_ok:
        projection = 'overdelegated'
    elif alignment_score < 0.62:
        projection = 'operator-soft'

    simple_summary = 'Stage-2 的物质承载层预算受控。'
    if projection == 'operator-soft':
        simple_summary = 'Stage-2 还在受控，但承载面偏软，需要补强。'
    elif projection == 'overdelegated':
        simple_summary = 'Stage-2 承载层拿了过多权限，需要继续收口。'

    return {
        'carrier_mode': 'material_operator_bound',
        'semantic_source': 'reader_audit_and_information_chain_only',
        'stage2_role': 'physical_operator_carrier',
        'reader_load_share': round(reader_load, 6),
        'audit_load_share': round(audit_load, 6),
        'protocol_load_share': round(protocol_load, 6),
        'operator_alignment_score': round(alignment_score, 6),
        'overdelegation_risk': overdelegation_risk,
        'delegation_ratio': round(delegation_ratio, 6),
        'operator_projection': projection,
        'simple_summary': simple_summary,
        'budget_surface': {
            'allowed_budget': round(allowed_budget, 6),
            'chain_factor': round(chain_factor, 6),
            'backfill_pressure': round(backfill_pressure, 6),
        },
        'allocations': {
            'cell_operator': {'material': 'meta_neural_cell_body', 'assigned_load': scaled['cell_operator']},
            'link_operator': {'material': 'meta_neural_link', 'assigned_load': scaled['link_operator']},
            'matrix_operator': {'material': 'operator_matrix_lane', 'assigned_load': scaled['matrix_operator']},
            'mirror_operator': {'material': 'mirror_unit', 'assigned_load': scaled['mirror_operator']},
        },
        'authority_ok': authority_ok,
    }
