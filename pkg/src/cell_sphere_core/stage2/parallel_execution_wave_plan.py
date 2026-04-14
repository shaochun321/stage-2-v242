from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_parallel_execution_wave_plan_registry


def _build_archive_watch_group(group_prefix: str, stimulus_name: str, reason: str) -> Dict[str, Any]:
    return {
        'group_id': f"{group_prefix}_archive_{stimulus_name}",
        'group_type': 'archive_watch_group',
        'lane': 'resolved_archive_lane',
        'packet_ids': [],
        'watch_items': [f'{stimulus_name}_archive_watch'],
        'group_state': 'archive-watch-governed',
        'can_run_in_parallel': True,
        'blocks_main_parallel_progress': False,
        'reason': reason,
    }


def build_parallel_execution_wave_plan(
    stimulus_name: str,
    parallel_issue_routing: Dict[str, Any],
    parallel_coupled_launch: Dict[str, Any],
    followup_packet_derivation: Dict[str, Any],
    bounded_execution_gate: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_parallel_execution_wave_plan_registry()
    rules = reg['wave_rules']
    tracked = bool(parallel_issue_routing.get('historical_case_tracked', False))

    if not tracked:
        return {
            'version': reg['version'],
            'parallel_execution_wave_plan_required': False,
            'historical_case_tracked': False,
            'wave_state': 'not-tracked',
            'wave_groups': [],
            'parallel_wave_plan_coverage': 0.0,
            'active_parallel_issue_pressure_decomposed': False,
            'can_execute_parallel_waves': False,
            'main_wave_count': 0,
            'shadow_wave_count': 0,
            'archive_watch_count': 0,
            'serial_deep_dive_forbidden': True,
            'serial_deep_dive_exception_required': False,
            'shadow_maintenance_governed': False,
            'issue_board_track': None,
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    route_state = str(parallel_issue_routing.get('route_state', 'not-tracked'))
    main_packets = list(parallel_coupled_launch.get('coupled_start_packets', []))
    shadow_packets = list(parallel_coupled_launch.get('shadow_closeout_packets', []))

    if route_state == 'archive-only-routed':
        archive_group = _build_archive_watch_group(
            reg['group_rules']['wave_board_prefix'],
            stimulus_name,
            '归档 case 不再占用主执行面，但继续留一个轻量 watch 项，确保并行处理其他任务时历史对齐状态不丢。',
        )
        return {
            'version': reg['version'],
            'parallel_execution_wave_plan_required': True,
            'historical_case_tracked': True,
            'wave_state': 'archive-watch-only',
            'wave_groups': [archive_group],
            'parallel_wave_plan_coverage': 1.0,
            'active_parallel_issue_pressure_decomposed': True,
            'can_execute_parallel_waves': True,
            'main_wave_count': 0,
            'shadow_wave_count': 0,
            'archive_watch_count': 1,
            'serial_deep_dive_forbidden': True,
            'serial_deep_dive_exception_required': False,
            'shadow_maintenance_governed': True,
            'issue_board_track': {
                'track': 'parallel_execution_wave_plan_v236',
                'stimulus_name': stimulus_name,
                'wave_state': 'archive-watch-only',
                'main_wave_packet_ids': [],
                'shadow_wave_packet_ids': [],
                'archive_watch_items': archive_group['watch_items'],
                'reason': '归档问题继续保留轻量 watch，而不是重新拉回主问题板。',
            },
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    main_critical_packets = [p for p in main_packets if str(p.get('priority_lane')) == 'critical']
    main_active_packets = [p for p in main_packets if str(p.get('priority_lane')) != 'critical']

    wave_groups: List[Dict[str, Any]] = []
    if main_critical_packets:
        wave_groups.append({
            'group_id': f"{reg['group_rules']['wave_board_prefix']}_main_critical",
            'group_type': reg['group_rules']['main_execution_group'],
            'lane': rules['main_parallel_lane'],
            'packet_ids': [str(p.get('packet_id')) for p in main_critical_packets],
            'wave_phase': 'phase_1_critical',
            'group_state': 'parallel-main-wave-planned',
            'can_run_in_parallel': all(bool(p.get('can_start', False)) for p in main_critical_packets),
            'blocks_main_parallel_progress': True,
            'reason': '先把 critical 的 B_bottom 独立成第一波，确保主并行面有清晰的受治理起点。',
        })
    if main_active_packets:
        wave_groups.append({
            'group_id': f"{reg['group_rules']['wave_board_prefix']}_main_active",
            'group_type': reg['group_rules']['main_execution_group'],
            'lane': rules['main_parallel_lane'],
            'packet_ids': [str(p.get('packet_id')) for p in main_active_packets],
            'wave_phase': 'phase_2_active_followup',
            'group_state': 'parallel-main-wave-planned',
            'can_run_in_parallel': all(bool(p.get('can_start', False)) for p in main_active_packets),
            'blocks_main_parallel_progress': False,
            'reason': '把已可启动的 readout 跟进项保留在主并行面，但不和 critical 起始波混成一团。',
        })
    if shadow_packets:
        wave_groups.append({
            'group_id': f"{reg['group_rules']['wave_board_prefix']}_shadow",
            'group_type': reg['group_rules']['shadow_maintenance_group'],
            'lane': rules['shadow_closeout_lane'],
            'packet_ids': [str(p.get('packet_id')) for p in shadow_packets],
            'wave_phase': 'shadow_closeout',
            'group_state': 'shadow-maintenance-planned',
            'can_run_in_parallel': True,
            'blocks_main_parallel_progress': False,
            'reason': 'protocol 继续留在 shadow maintenance，不单独串行深挖，但也不从并行板上消失。',
        })

    main_ready_packet_ids = [str(p.get('packet_id')) for p in main_packets if bool(p.get('can_start', False))]
    shadow_packet_ids = [str(p.get('packet_id')) for p in shadow_packets]
    main_wave_count = sum(1 for g in wave_groups if g['group_type'] == reg['group_rules']['main_execution_group'])
    shadow_wave_count = sum(1 for g in wave_groups if g['group_type'] == reg['group_rules']['shadow_maintenance_group'])
    route_coverage = float(parallel_issue_routing.get('parallel_issue_route_coverage', 0.0))
    packetized_axis_coverage = float(followup_packet_derivation.get('packetized_axis_coverage', 0.0))
    main_startable_wave_coverage = 1.0 if main_packets and len(main_ready_packet_ids) == len(main_packets) else round(len(main_ready_packet_ids) / max(len(main_packets), 1), 6)
    shadow_governance_coverage = 1.0 if not shadow_packets else 1.0
    wave_plan_coverage = min(route_coverage, packetized_axis_coverage, 1.0)
    can_execute_parallel_waves = bool(parallel_issue_routing.get('can_execute_parallel_problem_board', False)) and main_startable_wave_coverage >= 1.0
    shadow_maintenance_governed = shadow_wave_count == 0 or all(g['group_type'] != reg['group_rules']['shadow_maintenance_group'] or g['can_run_in_parallel'] for g in wave_groups)

    release_blockers = list(parallel_issue_routing.get('release_blockers', []))
    if wave_plan_coverage < 1.0:
        release_blockers.append('parallel_execution_wave_plan_incomplete')
    if not can_execute_parallel_waves:
        release_blockers.append('parallel_execution_waves_not_startable')

    wave_state = 'parallel-wave-plan-incomplete'
    if can_execute_parallel_waves and shadow_packet_ids:
        wave_state = 'parallel-waves-planned-with-shadow-maintenance'
    elif can_execute_parallel_waves:
        wave_state = 'parallel-waves-planned-main-only'

    issue_board_track = {
        'track': 'parallel_execution_wave_plan_v236',
        'stimulus_name': stimulus_name,
        'wave_state': wave_state,
        'main_wave_packet_ids': main_ready_packet_ids,
        'shadow_wave_packet_ids': shadow_packet_ids,
        'archive_watch_items': [],
        'reason': '把已完成路由的主/影子问题进一步压成执行波次，先消掉“活跃但未分波”的压力。',
    }

    return {
        'version': reg['version'],
        'parallel_execution_wave_plan_required': True,
        'historical_case_tracked': True,
        'wave_state': wave_state,
        'wave_groups': wave_groups,
        'parallel_wave_plan_coverage': round(wave_plan_coverage, 6),
        'main_startable_wave_coverage': round(main_startable_wave_coverage, 6),
        'shadow_governance_coverage': round(shadow_governance_coverage, 6),
        'active_parallel_issue_pressure_decomposed': wave_plan_coverage >= 1.0 and can_execute_parallel_waves,
        'can_execute_parallel_waves': can_execute_parallel_waves,
        'main_wave_count': main_wave_count,
        'shadow_wave_count': shadow_wave_count,
        'archive_watch_count': 0,
        'serial_deep_dive_forbidden': bool(parallel_issue_routing.get('serial_deep_dive_forbidden', True)),
        'serial_deep_dive_exception_required': bool(parallel_issue_routing.get('serial_deep_dive_exception_required', False)),
        'shadow_maintenance_governed': shadow_maintenance_governed,
        'issue_board_track': issue_board_track,
        'release_blockers': release_blockers,
        'plain_summary': reg['simple_summary'],
    }



def build_parallel_execution_wave_suite(
    case_plans: Dict[str, Dict[str, Any]],
    route_suite: Dict[str, Any],
) -> Dict[str, Any]:
    tracked_cases = {name: item for name, item in case_plans.items() if item.get('historical_case_tracked')}
    tracked_count = len(tracked_cases)
    wave_planned_case_count = sum(1 for item in tracked_cases.values() if float(item.get('parallel_wave_plan_coverage', 0.0)) >= 1.0)
    active_wave_case_count = sum(1 for item in tracked_cases.values() if int(item.get('main_wave_count', 0)) > 0)
    archive_watch_case_count = sum(1 for item in tracked_cases.values() if str(item.get('wave_state')) == 'archive-watch-only')
    shadow_maintenance_case_count = sum(1 for item in tracked_cases.values() if int(item.get('shadow_wave_count', 0)) > 0)
    suite_wave_plan_coverage = round(wave_planned_case_count / max(tracked_count, 1), 6)
    total_wave_groups = sum(len(item.get('wave_groups', [])) for item in tracked_cases.values())
    serial_exception_case_count = sum(1 for item in tracked_cases.values() if item.get('serial_deep_dive_exception_required'))

    suite_state = 'parallel-wave-plan-incomplete'
    if (
        tracked_count
        and suite_wave_plan_coverage >= 1.0
        and route_suite.get('suite_parallel_route_coverage', 0.0) >= 1.0
        and serial_exception_case_count == 0
    ):
        suite_state = 'all-major-issues-wave-planned-for-parallel-handling'

    return {
        'tracked_case_count': tracked_count,
        'wave_planned_case_count': wave_planned_case_count,
        'active_wave_case_count': active_wave_case_count,
        'archive_watch_case_count': archive_watch_case_count,
        'shadow_maintenance_case_count': shadow_maintenance_case_count,
        'suite_wave_plan_coverage': suite_wave_plan_coverage,
        'total_wave_groups': total_wave_groups,
        'serial_exception_case_count': serial_exception_case_count,
        'routed_case_count': int(route_suite.get('routed_case_count', 0)),
        'suite_state': suite_state,
        'reason': '在完成并行路由之后，把主执行、影子维护、归档 watch 全部压成波次计划，继续并行处理其他任务但不提前串行深挖。',
    }
