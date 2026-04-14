from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_information_chain_registry


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def _ladder(reg: Dict[str, Any]) -> List[Dict[str, Any]]:
    tiers = list(reg.get('release_contract', {}).get('tiers', []))
    return tiers or [
        {'tier': 'hold', 'mode': 'hold', 'min_alignment': 0.0, 'min_operator': 0.0, 'max_overdelegation': 1.0, 'max_tasks': 999, 'budget_scale': 0.0, 'parallel_operator_units': 0, 'recursive_depth_delta': 0, 'simple_note': '先补链路，Stage-2 暂不放大。'}
    ]


def build_stage2_scaling_gate(
    info_chain: Dict[str, Any],
    backfill: Dict[str, Any],
    material_operator: Dict[str, Any],
    governance: Dict[str, Any],
    queue: List[Dict[str, Any]],
    direct_chain: Dict[str, Any] | None = None,
    trajectory_binding: Dict[str, Any] | None = None,
    trajectory_backfill_binding: Dict[str, Any] | None = None,
    trajectory_release_binding: Dict[str, Any] | None = None,
    semantic_chain_archive: Dict[str, Any] | None = None,
) -> Dict[str, Any]:
    reg = load_information_chain_registry()
    release = reg.get('release_contract', {})
    ladder = _ladder(reg)
    alignment_score = float(info_chain.get('alignment_score', 0.0))
    operator_alignment = float(material_operator.get('operator_alignment_score', 0.0))
    overdelegation_risk = float(material_operator.get('overdelegation_risk', 0.0))
    task_count = int(backfill.get('task_count', 0))
    promotion_allowed = bool(governance.get('promotion_allowed', False))
    critical_open = any(bool(row.get('must_complete_before_scale', False)) for row in backfill.get('tasks', []))

    direct_chain = direct_chain or {}
    archive_summary = (semantic_chain_archive or {}).get('summary', {})
    trajectory_binding = trajectory_binding or {}
    trajectory_backfill_binding = trajectory_backfill_binding or {}
    trajectory_release_binding = trajectory_release_binding or {}
    direct_chain_score = float(direct_chain.get('chain_alignment_score', 1.0))
    blockers: List[str] = []
    if not promotion_allowed:
        blockers.append('reader_audit_not_cleared')
    if critical_open and alignment_score < float(release.get('alignment_score_for_limited_scale', 0.72)):
        blockers.append('critical_backfill_axes_open')
    if direct_chain and direct_chain.get('status') != 'chain-bound':
        blockers.append('direct_chain_not_bound')
    for blocker in trajectory_binding.get('release_blockers', []):
        if blocker not in blockers:
            blockers.append(blocker)
    for blocker in trajectory_backfill_binding.get('release_blockers', []):
        if blocker not in blockers:
            blockers.append(blocker)
    for blocker in trajectory_release_binding.get('release_blockers', []):
        if blocker not in blockers:
            blockers.append(blocker)
    if archive_summary and float(archive_summary.get('archive_completeness_score', 1.0)) < 0.9:
        if 'semantic_chain_archive_incomplete' not in blockers:
            blockers.append('semantic_chain_archive_incomplete')

    selected = ladder[0]
    for tier in ladder[1:]:
        if alignment_score < float(tier.get('min_alignment', 0.0)):
            continue
        if operator_alignment < float(tier.get('min_operator', 0.0)):
            continue
        if overdelegation_risk > float(tier.get('max_overdelegation', 1.0)):
            continue
        if task_count > int(tier.get('max_tasks', 999)):
            continue
        ceiling = str(trajectory_release_binding.get('eligible_release_ceiling', 'unrestricted'))
        if ceiling != 'unrestricted':
            order = [row['tier'] for row in ladder]
            if tier.get('tier') in order and ceiling in order and order.index(tier['tier']) > order.index(ceiling):
                continue
        if not promotion_allowed:
            continue
        selected = tier

    if blockers and selected.get('tier') != 'hold':
        selected = ladder[0]

    readiness_index = _clip01(0.42 * alignment_score + 0.28 * operator_alignment + 0.15 * max(0.0, 1.0 - overdelegation_risk) + 0.15 * direct_chain_score)
    budget_scale = float(selected.get('budget_scale', 0.0))
    stage2_growth_budget = round(readiness_index * budget_scale, 6)
    budget_band = [round(max(0.0, stage2_growth_budget * 0.72), 6), round(stage2_growth_budget, 6)]

    priority_backfill_axes = []
    for task in backfill.get('tasks', [])[:4]:
        priority_backfill_axes.append({
            'axis': task['axis'],
            'deficit': task['deficit'],
            'priority_lane': task.get('priority_lane', 'active'),
            'must_complete_before_scale': task.get('must_complete_before_scale', False),
        })

    hot_residuals = []
    for row in queue[:6]:
        if row['priority'] <= 0:
            continue
        hot_residuals.append({
            'residual_id': row['residual_id'],
            'priority': row['priority'],
            'patch': row['patch'],
        })

    tier_name = str(selected.get('tier', 'hold'))
    release_mode = str(selected.get('mode', 'hold'))
    simple_summary = str(selected.get('simple_note', '先补链路，Stage-2 暂不放大。'))

    if tier_name == 'hold' and not blockers and task_count <= int(release.get('soft_hold_task_limit', 3)):
        simple_summary = '可以继续很小的一步，但先补最关键缺口。'

    next_candidate = tier_name
    for tier in ladder:
        if tier['tier'] == tier_name:
            continue
        if float(tier.get('min_alignment', 0.0)) > alignment_score or float(tier.get('min_operator', 0.0)) > operator_alignment:
            next_candidate = tier['tier']
            break

    return {
        'version': reg['version'],
        'release_mode': release_mode,
        'release_tier': tier_name,
        'release_budget_ladder': ladder,
        'readiness_index': round(readiness_index, 6),
        'stage2_growth_budget': stage2_growth_budget,
        'budget_band': budget_band,
        'allowed_parallel_operator_units': int(selected.get('parallel_operator_units', 0)),
        'allowed_recursive_depth_delta': int(selected.get('recursive_depth_delta', 0)),
        'blockers': blockers,
        'priority_backfill_axes': priority_backfill_axes,
        'hot_residuals': hot_residuals,
        'release_requirements': release,
        'next_candidate_tier': next_candidate,
        'simple_summary': simple_summary,
        'direct_chain_score': round(direct_chain_score, 6),
        'trajectory_binding_score': round(float(trajectory_binding.get('trajectory_binding_score', 0.0)), 6),
        'trajectory_backfill_binding_score': round(float(trajectory_backfill_binding.get('binding_score', 0.0)), 6),
        'trajectory_release_progress_ratio': round(float(trajectory_release_binding.get('progress_ratio', 0.0)), 6),
        'trajectory_release_ceiling': trajectory_release_binding.get('eligible_release_ceiling', 'unrestricted'),
        'next_small_steps': [
            '先修最高优先级 backfill 轴',
            '按当前 tier 的预算档位限制 Stage-2 承载',
            '补清 Stage-1 到 Stage-2 的直达承载链',
            '继续并行处理高优先级残差',
        ],
    }
