from __future__ import annotations

from typing import Any, Dict, List, Set

from .registries import load_historical_priority_registry


def build_historical_priority_focus(
    historical_backtest: Dict[str, Any],
    info_chain_alignment: Dict[str, Any],
    trajectory_release_binding: Dict[str, Any],
    trajectory_subject_formalization: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_historical_priority_registry()
    active_cases = [c for c in historical_backtest.get('cases', {}).values() if c.get('status') != 'resolved']
    active_case_ids = [c['case_id'] for c in active_cases]
    required_axes: Set[str] = set()
    open_blockers: List[str] = []
    for case in active_cases:
        required_axes.update(case.get('required_axes', []))
        open_blockers.extend(case.get('open_blockers', []))

    alignment_score = float(info_chain_alignment.get('alignment_score', 0.0))
    release_mode = trajectory_release_binding.get('release_mode', 'hold')
    formalization_gap = float(trajectory_subject_formalization.get('assessment', {}).get('formalization_gap', 1.0))
    cfg = reg['priority_contract']

    prioritize_historical = bool(active_cases) or alignment_score < float(cfg['alignment_floor_for_subject_deepening']) or release_mode == 'hold'
    subject_mode = 'maintenance_only' if prioritize_historical else 'bounded_deepening'

    primary_lanes = ['historical_backtest', 'information_chain_backfill', 'trajectory_release_binding']
    if not active_cases and release_mode != 'hold':
        primary_lanes = ['trajectory_release_binding', 'information_chain_backfill', 'historical_backtest']

    deferred_lanes = ['trajectory_subject_formalization'] if subject_mode == 'maintenance_only' else []
    issue_board_targets = sorted(required_axes)[: cfg['max_primary_axes_to_surface']]

    return {
        'version': reg['version'],
        'priority_contract': reg['priority_contract'],
        'status': {
            'prioritize_historical_problems': prioritize_historical,
            'subject_record_mode': subject_mode,
            'active_historical_case_ids': active_case_ids,
            'active_historical_case_count': len(active_cases),
            'required_backfill_axes_from_history': sorted(required_axes),
            'release_mode': release_mode,
            'alignment_score': round(alignment_score, 6),
            'subject_formalization_gap': round(formalization_gap, 6),
        },
        'primary_lanes': primary_lanes,
        'deferred_lanes': deferred_lanes,
        'issue_board_targets': issue_board_targets,
        'open_blockers': sorted(set(open_blockers))[:20],
        'simple_summary': _summary(prioritize_historical, active_cases, required_axes, release_mode),
    }


def _summary(prioritize_historical: bool, active_cases: List[Dict[str, Any]], required_axes: Set[str], release_mode: str) -> str:
    if prioritize_historical:
        if active_cases:
            axes = '、'.join(sorted(required_axes)) if required_axes else '未定位'
            return f'当前应优先解决历史问题与回测，尤其补齐 {axes} 这些与活跃 hard case 直接相关的信息链路；主体记录只做维护性深化。'
        return '当前仍应优先保持历史问题与信息链补齐在主线上，主体记录不宜继续深挖。'
    return f'历史问题已基本收口，可在 {release_mode} 前提下对主体记录做有限深化。'
