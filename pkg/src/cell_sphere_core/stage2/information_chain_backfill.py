from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_information_chain_registry


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def build_information_chain_backfill(
    info_chain: Dict[str, Any],
    material_operator: Dict[str, Any],
    governance: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_information_chain_registry()
    contract = reg.get('backfill_contract', {})
    release = reg.get('release_contract', {})
    completeness = info_chain.get('completeness', {})
    preferred = contract.get('preferred_backfill_order', ['bottom', 'readout', 'protocol', 'process'])
    open_axes = list(info_chain.get('incomplete_axes', []))
    axis_scores = {
        'bottom': float(completeness.get('bottom_completeness', 1.0)),
        'process': float(completeness.get('process_completeness', 1.0)),
        'readout': float(completeness.get('readout_completeness', 1.0)),
        'protocol': float(completeness.get('protocol_completeness', 1.0)),
    }
    critical_axes = set(release.get('critical_axes_before_scale', ['bottom', 'readout']))
    tasks: List[Dict[str, Any]] = []
    for axis in preferred:
        if axis not in open_axes:
            continue
        deficit = round(max(0.0, 1.0 - axis_scores[axis]), 6)
        priority_lane = 'active'
        if deficit >= float(contract.get('critical_deficit_floor', 0.42)) or axis in critical_axes:
            priority_lane = 'critical'
        elif deficit <= 0.20:
            priority_lane = 'watch'
        tasks.append(
            {
                'task_id': f'B_{axis}',
                'axis': axis,
                'deficit': deficit,
                'bundle': 'parallel_bounded_backfill',
                'target_object': 'O014',
                'target_program': 'P011',
                'priority_lane': priority_lane,
                'must_complete_before_scale': axis in critical_axes,
                'simple_note': f'补齐 {axis} 这段信息链，先补最弱环节，不重开主线。',
            }
        )

    lane_order = {'critical': 0, 'active': 1, 'watch': 2}
    tasks.sort(key=lambda row: (lane_order.get(row['priority_lane'], 9), -row['deficit'], row['axis']))
    max_open = int(contract.get('max_open_axes_before_hold', 3))
    open_count = len(open_axes)
    continuation_mode = 'alignment-ready'
    if open_count:
        continuation_mode = 'guided-continuation'
    if open_count > max_open:
        continuation_mode = 'hold-for-backfill'

    authority_ok = bool(material_operator.get('authority_ok', False)) and governance.get('operation_mode', '').startswith('reader_audit_primary')
    backfill_strength = _clip01(sum(row['deficit'] for row in tasks) / max(len(tasks), 1)) if tasks else 0.0
    simple_summary = '信息链基本对齐，可以继续。'
    if continuation_mode == 'guided-continuation':
        simple_summary = '信息链还没补完，但已经拆成可并行补齐的小包，可以继续推进。'
    elif continuation_mode == 'hold-for-backfill':
        simple_summary = '未完成的信息链缺口太多，先补链路，再继续放大 Stage-2。'

    return {
        'version': reg['version'],
        'continuation_mode': continuation_mode,
        'open_axes': open_axes,
        'task_count': len(tasks),
        'tasks': tasks,
        'backfill_strength': round(backfill_strength, 6),
        'authority_ok': authority_ok,
        'simple_summary': simple_summary,
        'contract': contract,
    }
