from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_trajectory_backfill_registry


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def build_trajectory_backfill_binding(
    trajectory_binding: Dict[str, Any],
    backfill: Dict[str, Any],
    info_chain: Dict[str, Any],
    direct_chain: Dict[str, Any] | None = None,
) -> Dict[str, Any]:
    reg = load_trajectory_backfill_registry()
    contract = reg['required_axes_contract']
    required_axes = list(contract['whole_trajectory_required_axes']) if trajectory_binding.get('whole_trajectory_required') else []
    open_tasks = list(backfill.get('tasks', []))
    open_required = [row for row in open_tasks if row.get('axis') in required_axes]
    comp = info_chain.get('completeness', {})
    score_map = {
        'bottom': float(comp.get('bottom_completeness', 1.0)),
        'process': float(comp.get('process_completeness', 1.0)),
        'readout': float(comp.get('readout_completeness', 1.0)),
        'protocol': float(comp.get('protocol_completeness', 1.0)),
    }
    minimum = float(contract['minimum_axis_score_for_clear'])
    required_axis_scores = {axis: round(score_map.get(axis, 1.0), 6) for axis in required_axes}
    uncleared_axes = [axis for axis in required_axes if score_map.get(axis, 1.0) < minimum]
    critical_lanes = set(contract['critical_lanes'])
    critical_required = [row for row in open_required if row.get('priority_lane') in critical_lanes]
    if required_axes:
        binding_score = _clip01(sum(score_map.get(axis, 1.0) for axis in required_axes) / max(len(required_axes), 1))
    else:
        binding_score = 1.0
    blockers: List[str] = []
    if required_axes and reg['binding_rules']['whole_trajectory_required_cases_add_release_blocker_until_required_axes_clear']:
        if open_required or uncleared_axes:
            blockers.append('whole_trajectory_backfill_not_cleared')
        if critical_required:
            blockers.append('critical_trajectory_backfill_axes_open')
    issue_board_required = bool(required_axes and reg['binding_rules']['whole_trajectory_required_cases_must_bind_issue_board_to_backfill_track'] and (open_required or uncleared_axes))
    issue_board_track = None
    if issue_board_required:
        issue_board_track = {
            'track': 'trajectory_required_backfill',
            'reason': '复杂 case 已按整轨标准识别，必须把具体要补的 bottom/readout/protocol 信息链缺口推到主问题板前排。',
            'weight': round(max(0.38, 1.0 - binding_score), 6),
            'open_items': max(1, len(open_required) or len(uncleared_axes)),
        }
    direct_chain_score = float((direct_chain or {}).get('chain_alignment_score', 1.0))
    return {
        'version': reg['version'],
        'whole_trajectory_required': bool(required_axes),
        'required_axes': required_axes,
        'required_axis_scores': required_axis_scores,
        'uncleared_axes': uncleared_axes,
        'open_required_tasks': open_required,
        'critical_required_tasks': critical_required,
        'binding_score': round(binding_score, 6),
        'release_blockers': blockers,
        'issue_board_required': issue_board_required,
        'issue_board_track': issue_board_track,
        'minimum_axis_score_for_clear': minimum,
        'direct_chain_score': round(direct_chain_score, 6),
        'simple_summary': reg['simple_summary'],
    }
