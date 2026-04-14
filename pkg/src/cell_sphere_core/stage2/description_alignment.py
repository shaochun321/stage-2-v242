from __future__ import annotations

from typing import Any, Dict

from .registries import load_description_alignment_registry


def _pick_mapping(best: Dict[str, Any], reg: Dict[str, Any]) -> Dict[str, Any]:
    family = str(best.get('family', ''))
    descriptor = str(best.get('dominant_descriptor', ''))
    for item in reg['issue_mappings']:
        if item['family'] == family and item['descriptor_contains'] in descriptor:
            return item
    return reg['fallback_issue']


def build_description_alignment(
    description_search: Dict[str, Any],
    governance: Dict[str, Any],
    info_chain: Dict[str, Any],
    direct_chain: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_description_alignment_registry()
    best = description_search.get('best_model', {})
    mapping = _pick_mapping(best, reg)
    stability = float(best.get('stability', 0.0))
    overall = float(best.get('overall_score', 0.0))
    chain_alignment = float(direct_chain.get('chain_alignment_score', 0.0))
    info_alignment = float(info_chain.get('alignment_score', 0.0))
    governed_conf = float(governance.get('governed_semantic_projection', {}).get('semantic_confidence', 0.0))
    current = str(description_search.get('current_semantic_label', ''))
    replay = str(description_search.get('replayed_semantic_label', ''))
    mapped = str(mapping['issue_board_label'])
    eligible = (
        stability >= float(reg['stability_floor'])
        and governed_conf >= float(reg['governance_confidence_floor'])
        and info_alignment >= 0.55
        and chain_alignment >= 0.55
    )
    if mapped == 'untranslated_sidecar_descriptor':
        lane = 'sidecar_only'
    elif mapping.get('promotion_lane') == 'hold_for_governance' or not governance.get('promotion_allowed', False):
        lane = 'hold_for_governance'
    elif eligible:
        lane = 'candidate_for_issue_board'
    else:
        lane = 'sidecar_only'

    if current != replay:
        mismatch_note = f'当前语义 {current} 与重放语义 {replay} 尚未对齐，先以 reader/audit 可接受的问题语言记录。'
    else:
        mismatch_note = f'当前语义 {current} 与重放语义保持一致，可尝试进入治理问题语言。'

    coverage = 0.45 * stability + 0.20 * overall + 0.20 * info_alignment + 0.15 * chain_alignment
    return {
        'version': reg['version'],
        'mode': 'reader_audit_description_alignment',
        'best_model': best,
        'selected_issue_mapping': mapping,
        'issue_board_label': mapped,
        'reader_phrase': mapping['reader_phrase'],
        'audit_phrase': mapping['audit_phrase'],
        'promotion_lane': lane,
        'governance_eligible': eligible,
        'governed_confidence': round(governed_conf, 6),
        'reader_audit_coverage': round(coverage, 6),
        'current_semantic_label': current,
        'replayed_semantic_label': replay,
        'alignment_note': mismatch_note,
        'plain_summary': f"把最稳定描述翻译成 reader/audit 语言：{mapping['reader_phrase']}；当前进入路径为 {lane}。",
    }
