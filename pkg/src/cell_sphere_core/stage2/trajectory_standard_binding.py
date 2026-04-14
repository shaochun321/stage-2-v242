from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_semantic_standard_registry, load_trajectory_binding_registry


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def build_trajectory_standard_binding(
    semantic_standard_candidate: Dict[str, Any],
    info_chain: Dict[str, Any],
    direct_chain: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_trajectory_binding_registry()
    std = load_semantic_standard_registry()
    th = reg['binding_thresholds']
    whole_required = bool(semantic_standard_candidate['trajectory_capacity']['whole_trajectory_required'])
    shortcut_allowed = bool(semantic_standard_candidate['snapshot_shortcut']['allowed'])
    alignment = float(info_chain.get('alignment_score', 0.0))
    chain_score = float(direct_chain.get('chain_alignment_score', 0.0))
    coverage = float(direct_chain.get('correspondence_coverage', 0.0))
    capacity_ok = bool(semantic_standard_candidate['trajectory_capacity']['capacity_satisfied'])
    convergence = float(semantic_standard_candidate['scores']['trajectory_convergence'])
    score = _clip01(0.34 * alignment + 0.34 * chain_score + 0.20 * coverage + 0.12 * (1.0 if capacity_ok else 0.0))
    blockers: List[str] = []
    if whole_required and reg['binding_rules']['full_trajectory_required_cases_add_release_blocker_until_bound']:
        generic_gap = (
            score < float(th['trajectory_binding_score_for_release'])
            or chain_score < float(th['direct_chain_floor_for_whole_trajectory'])
            or alignment < float(th['alignment_floor_for_whole_trajectory'])
            or not capacity_ok
        )
        if generic_gap:
            blockers.append('whole_trajectory_binding_not_cleared')
        if chain_score < float(th['direct_chain_floor_for_whole_trajectory']):
            blockers.append('direct_chain_floor_not_reached')
        if alignment < float(th['alignment_floor_for_whole_trajectory']):
            blockers.append('trajectory_alignment_floor_not_reached')
    if shortcut_allowed and std.get('binding_contract', {}).get('snapshot_shortcut_can_never_upgrade_release_by_itself', False):
        blockers.append('snapshot_shortcut_cannot_upgrade_release_alone')
    issue_board_required = bool(whole_required or score < float(th['trajectory_binding_score_for_issue_board_clear']))
    issue_board_track = {
        'track': 'unified_trajectory_standard_binding',
        'reason': '统一整轨标准必须真正绑定到放行门和主问题板上，不能只停留在标准文本里。',
        'weight': round(max(0.36, 1.0 - score), 6),
        'open_items': max(1, len(blockers)),
    } if issue_board_required else None
    return {
        'version': reg['version'],
        'standard_name': std['unified_standard']['name'],
        'whole_trajectory_required': whole_required,
        'snapshot_shortcut_allowed': shortcut_allowed,
        'trajectory_binding_score': round(score, 6),
        'release_blockers': blockers,
        'release_ready': len([b for b in blockers if b != 'snapshot_shortcut_cannot_upgrade_release_alone']) == 0,
        'issue_board_required': issue_board_required,
        'issue_board_track': issue_board_track,
        'binding_thresholds': th,
        'simple_summary': reg['simple_summary'],
        'binding_readout': {
            'trajectory_convergence': round(convergence, 6),
            'chain_alignment_score': round(chain_score, 6),
            'correspondence_coverage': round(coverage, 6),
            'alignment_score': round(alignment, 6),
        },
    }
