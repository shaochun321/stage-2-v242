from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_trajectory_release_registry


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def build_trajectory_release_binding(
    trajectory_binding: Dict[str, Any],
    trajectory_backfill_binding: Dict[str, Any],
    backfill: Dict[str, Any],
    info_chain: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_trajectory_release_registry()
    rules = reg['progress_rules']
    required = bool(trajectory_binding.get('whole_trajectory_required', False))
    binding_score = float(trajectory_backfill_binding.get('binding_score', 1.0))
    uncleared_axes = list(trajectory_backfill_binding.get('uncleared_axes', []))
    open_required_tasks = list(trajectory_backfill_binding.get('open_required_tasks', []))
    critical_open = [row for row in open_required_tasks if row.get('priority_lane') in ('critical', 'active')]
    blockers: List[str] = []
    if required:
        if binding_score < float(rules['bounded_progress_floor']):
            blockers.append('trajectory_backfill_progress_below_bounded_progress_floor')
        if len(uncleared_axes) > int(rules['bounded_progress_max_uncleared_axes']):
            blockers.append('trajectory_required_axes_too_many_uncleared_for_bounded_progress')
        if critical_open:
            blockers.append('trajectory_required_critical_tasks_still_open')
    eligible_release_ceiling = 'unrestricted'
    if required:
        eligible_release_ceiling = str(rules['trajectory_required_cases_default_tier_ceiling'])
        if (
            binding_score >= float(rules['scale_up_floor'])
            and len(uncleared_axes) <= int(rules['scale_up_max_uncleared_axes'])
            and not critical_open
        ):
            eligible_release_ceiling = 'limited-scale-up-low'
    progress_ratio = 1.0
    if required:
        total_axes = max(1, len(trajectory_backfill_binding.get('required_axes', [])))
        total_tasks = max(1, len(open_required_tasks) or total_axes)
        progress_ratio = _clip01(
            0.7 * binding_score
            + 0.2 * max(0.0, 1.0 - len(uncleared_axes) / total_axes)
            + 0.1 * max(0.0, 1.0 - len(critical_open) / total_tasks)
        )
    summary = reg['simple_summary']
    if not required:
        summary = '这个 case 不需要整轨 backfill 进度绑定，可以按一般规则继续。'
    elif blockers:
        summary = '这个 case 虽然已识别为整轨必需，但具体 required axes 的 backfill 进度还不够，所以 release 升级继续被卡住。'
    else:
        summary = '这个 case 的整轨 required axes 进度已接近放行阈值，可以继续观察是否允许从 hold 小步退出。'
    return {
        'version': reg['version'],
        'whole_trajectory_required': required,
        'progress_ratio': round(progress_ratio, 6),
        'binding_score': round(binding_score, 6),
        'uncleared_axes': uncleared_axes,
        'critical_open_tasks': critical_open,
        'eligible_release_ceiling': eligible_release_ceiling,
        'release_blockers': blockers,
        'required_axis_scores': dict(trajectory_backfill_binding.get('required_axis_scores', {})),
        'bounded_progress_floor': float(rules['bounded_progress_floor']),
        'scale_up_floor': float(rules['scale_up_floor']),
        'simple_summary': summary,
    }
