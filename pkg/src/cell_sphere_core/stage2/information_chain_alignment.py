from __future__ import annotations

from typing import Any, Dict

from .registries import load_information_chain_registry


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def build_information_chain_alignment(
    metrics: Dict[str, float],
    semantic: Dict[str, Any],
    governance: Dict[str, Any],
    meta_neural: Dict[str, Any],
    material_operator: Dict[str, Any],
    substrate_entry: Dict[str, Any],
    transition_entry: Dict[str, Any] | None,
) -> Dict[str, Any]:
    reg = load_information_chain_registry()
    floors = reg['completion_floors']

    bottom = _clip01(0.57 * float(metrics.get('measurement_capture', 0.0)) + 0.43 * max(0.0, 1.0 - float(metrics.get('substrate_record_gap', 0.0))))
    process = _clip01(0.52 * float(metrics.get('translation_strength', 0.0)) + 0.48 * max(0.0, 1.0 - float(metrics.get('alignment_gap', 0.0))))
    readout = _clip01(0.50 * min(1.0, float(metrics.get('classification_margin', 0.0)) / 0.24) + 0.50 * float(metrics.get('observability_capture', 0.0)))
    protocol = _clip01(0.68 * float(metrics.get('transport_coherence', 0.0)) + 0.32 * float(metrics.get('information_retention_ratio', 1.0)))

    incomplete_axes = []
    for name, value, floor in [
        ('bottom', bottom, floors['bottom_floor']),
        ('process', process, floors['process_floor']),
        ('readout', readout, floors['readout_floor']),
        ('protocol', protocol, floors['protocol_floor']),
    ]:
        if value < float(floor):
            incomplete_axes.append(name)

    semantic_ok = semantic.get('semantic_label') in {'static_like', 'translation_like', 'translation_like_shell_stressed'}
    governance_ok = governance.get('promotion_allowed') or governance.get('governed_meta_neural_system', {}).get('carrier_authority') == 'subordinate'
    capacity_ok = bool(meta_neural.get('capacity_satisfied', False))
    operator_score = float(material_operator.get('operator_alignment_score', 0.0))
    alignment_score = _clip01((bottom + process + readout + protocol + operator_score + (1.0 if governance_ok else 0.0) + (1.0 if capacity_ok else 0.0)) / 7.0)

    status = 'aligned-but-incomplete'
    if incomplete_axes and alignment_score < float(floors['alignment_floor']):
        status = 'misaligned'
    elif incomplete_axes:
        status = 'deferred-backfill-required'
    if not semantic_ok:
        status = 'misaligned'

    transition_mode = transition_entry.get('dominant_mode') if transition_entry else 'initial-slice'
    simple_summary = 'Stage-1 和 Stage-2 目前基本对上了。'
    if status == 'deferred-backfill-required':
        simple_summary = '主线没坏，但信息链还有缺口，需要边建边补。'
    elif status == 'misaligned':
        simple_summary = '当前链路对齐不够，先修对齐，再放大 Stage-2。'

    return {
        'version': reg['version'],
        'continuation_policy': reg['continuation_policy'],
        'completion_floors': floors,
        'completeness': {
            'bottom_completeness': round(bottom, 6),
            'process_completeness': round(process, 6),
            'readout_completeness': round(readout, 6),
            'protocol_completeness': round(protocol, 6),
        },
        'incomplete_axes': incomplete_axes,
        'alignment_score': round(alignment_score, 6),
        'status': status,
        'simple_summary': simple_summary,
        'deferred_backfill_required': bool(incomplete_axes),
        'stage1_stage2_alignment': {
            'stage1_anchor': reg['stage_mapping']['stage1_anchor'],
            'stage2_anchor': reg['stage_mapping']['stage2_anchor'],
            'semantic_ok': semantic_ok,
            'governance_ok': governance_ok,
            'capacity_ok': capacity_ok,
            'operator_alignment_score': round(operator_score, 6),
            'transition_mode': transition_mode,
        },
        'substrate_surface': {
            'state_information_mass': round(float(substrate_entry.get('state_information_mass', 0.0)), 6),
            'sampled_fraction': round(float(substrate_entry.get('sampled_fraction', 0.0)), 6),
        },
        'material_operator_contract': reg['operator_contract'],
    }
