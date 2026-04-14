from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_family_remediation_registry


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def build_family_remediation(
    stimulus_name: str,
    historical_family_binding: Dict[str, Any],
    trajectory_backfill_binding: Dict[str, Any],
    trajectory_release_binding: Dict[str, Any],
    degradation_promotion: Dict[str, Any],
    information_chain_backfill: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_family_remediation_registry()
    rules = reg['gating_rules']
    highlighted = list(historical_family_binding.get('highlighted_families', []))
    remediation_items = list(historical_family_binding.get('remediation_items', []))
    required_axes = list(historical_family_binding.get('required_axes', []))
    open_required_tasks = list(trajectory_backfill_binding.get('open_required_tasks', []))
    all_backfill_tasks = list(information_chain_backfill.get('tasks', []))
    promoted = bool(degradation_promotion.get('temporary_mainline_promotion', False))
    family_focus = bool(historical_family_binding.get('historical_family_focus_required', False))
    hard_case_gate = stimulus_name == rules['hard_case_only_stimulus']

    family_remediation_required = bool(
        hard_case_gate
        and promoted
        and family_focus
        and highlighted
    )

    task_pool = open_required_tasks or all_backfill_tasks
    task_slots: List[Dict[str, Any]] = []
    families_with_slots = set()
    critical_binding_map: Dict[str, List[str]] = {}

    for item in remediation_items:
        family = str(item.get('semantic_family', ''))
        lane = str(item.get('priority_lane', 'active'))
        related_axes = list(item.get('related_axes', []))
        bound_tasks = [task for task in task_pool if task.get('axis') in related_axes]
        if bound_tasks:
            for task in bound_tasks:
                task_id = str(task.get('task_id', ''))
                task_slots.append({
                    'slot_id': f'FR_{family}_{task_id}',
                    'semantic_family': family,
                    'source': 'bound_backfill_task',
                    'axis': task.get('axis'),
                    'related_axes': related_axes,
                    'task_id': task_id,
                    'target_object': task.get('target_object', reg['execution_surface']['default_target_object']),
                    'target_program': task.get('target_program', reg['execution_surface']['default_target_program']),
                    'execution_object': reg['execution_surface']['execution_object'],
                    'execution_program': reg['execution_surface']['execution_program'],
                    'priority_lane': lane,
                    'must_complete_before_scale': bool(task.get('must_complete_before_scale', False)),
                    'projection_mode': 'direct-bind',
                    'reason': f'{family} 直接承接 {task_id}，把 {task.get("axis")} 轴 backfill 挂到 family remediation 槽位。',
                })
                families_with_slots.add(family)
                if lane == 'critical' or bool(task.get('must_complete_before_scale', False)):
                    critical_binding_map.setdefault(task_id, []).append(family)
        elif related_axes:
            projected_axis = next((axis for axis in related_axes if axis in required_axes), related_axes[0])
            task_slots.append({
                'slot_id': f'FR_{family}_{projected_axis}',
                'semantic_family': family,
                'source': 'projected_required_axis',
                'axis': projected_axis,
                'related_axes': related_axes,
                'task_id': None,
                'target_object': reg['execution_surface']['default_target_object'],
                'target_program': reg['execution_surface']['default_target_program'],
                'execution_object': reg['execution_surface']['execution_object'],
                'execution_program': reg['execution_surface']['execution_program'],
                'priority_lane': lane,
                'must_complete_before_scale': lane == 'critical' or projected_axis in reg['critical_axes'],
                'projection_mode': 'family-projected-slot',
                'reason': f'{family} 当前没有现成 backfill task，先用 {projected_axis} 轴生成受限 remediation 槽位，避免 family 计划断档。',
            })
            families_with_slots.add(family)

    lane_order = {'critical': 0, 'active': 1, 'watch': 2}
    task_slots.sort(key=lambda row: (lane_order.get(str(row['priority_lane']), 9), str(row['semantic_family']), str(row['axis']), str(row['task_id'] or '')))

    family_task_coverage = 1.0
    if highlighted:
        family_task_coverage = _clip01(len(families_with_slots) / len(highlighted))

    unbound_critical_tasks = []
    for task in trajectory_backfill_binding.get('critical_required_tasks', []):
        task_id = str(task.get('task_id', ''))
        families = critical_binding_map.get(task_id, [])
        if not families:
            unbound_critical_tasks.append({
                'task_id': task_id,
                'axis': task.get('axis'),
                'priority_lane': task.get('priority_lane'),
            })

    blockers: List[str] = []
    if family_remediation_required and family_task_coverage < float(rules['minimum_full_coverage']):
        blockers.append('family_task_projection_incomplete')
    if family_remediation_required and unbound_critical_tasks:
        blockers.append('critical_family_tasks_unbound')

    execution_readiness = 'not-required'
    readiness_reason = '该 case 不需要 family remediation。'
    if family_remediation_required:
        execution_readiness = 'planning-incomplete'
        readiness_reason = 'family remediation 已进入规划，但覆盖或绑定尚未闭合。'
        if family_task_coverage >= float(rules['minimum_full_coverage']) and not unbound_critical_tasks:
            ceiling = str(trajectory_release_binding.get('eligible_release_ceiling', ''))
            binding_score = float(trajectory_backfill_binding.get('binding_score', 0.0))
            if (
                ceiling in set(reg['readiness_rules']['bounded_progress_review_allowed_release_tiers'])
                and binding_score >= float(reg['readiness_rules']['bounded_progress_review_binding_floor'])
            ):
                execution_readiness = 'ready-for-bounded-progress-review'
                readiness_reason = 'family task 覆盖已闭合，critical 任务也已绑定，可以转入 bounded-progress review。'
            else:
                execution_readiness = 'family-plan-ready-awaiting-progress'
                readiness_reason = 'family task 计划已闭合，但整轨 backfill 进度还没到 bounded-progress review 门槛。'
        if execution_readiness == 'planning-incomplete':
            blockers.append('family_remediation_readiness_blur')

    issue_board_track = None
    if family_remediation_required:
        issue_board_track = {
            'track': 'historical_family_remediation',
            'families': highlighted,
            'slot_count': len(task_slots),
            'coverage': round(family_task_coverage, 6),
            'reason': '把历史 hard case 的 family 关注区压成可执行 task 槽位，方便并行推进并做 bounded-progress review。',
        }

    if not family_remediation_required:
        task_slots = []
        issue_board_track = None
        unbound_critical_tasks = []
        family_task_coverage = 0.0 if not highlighted else round(family_task_coverage, 6)
        blockers = []

    return {
        'version': reg['version'],
        'family_remediation_required': family_remediation_required,
        'highlighted_families': highlighted,
        'required_axes': required_axes,
        'family_task_slots': task_slots,
        'family_task_coverage': round(family_task_coverage, 6),
        'critical_task_bindings': critical_binding_map,
        'unbound_critical_tasks': unbound_critical_tasks,
        'execution_readiness': execution_readiness,
        'readiness_reason': readiness_reason,
        'issue_board_track': issue_board_track,
        'release_blockers': blockers,
        'plain_summary': reg['simple_summary'],
    }
