from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_parallel_issue_routing_registry


_ACTIVE_STATUSES = {'active-governed', 'shadow-closeout', 'review-only'}


def build_parallel_issue_routing(
    stimulus_name: str,
    parallel_historical_review: Dict[str, Any],
    parallel_coupled_launch: Dict[str, Any],
    followup_packet_derivation: Dict[str, Any],
    bounded_execution_gate: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_parallel_issue_routing_registry()
    routing_rules = reg['routing_rules']
    group_rules = reg['group_rules']
    tracked = bool(parallel_historical_review.get('historical_case_tracked', False))

    if not tracked:
        return {
            'version': reg['version'],
            'parallel_issue_routing_required': False,
            'historical_case_tracked': False,
            'route_state': 'not-tracked',
            'route_groups': [],
            'parallel_issue_route_coverage': 0.0,
            'all_major_problem_routes_defined': False,
            'can_execute_parallel_problem_board': False,
            'active_parallel_problem_count': 0,
            'main_parallel_packet_count': 0,
            'shadow_packet_count': 0,
            'serial_deep_dive_forbidden': bool(routing_rules.get('forbid_serial_deep_dive_before_parallel_issue_routing', True)),
            'serial_deep_dive_exception_required': False,
            'shadow_route_governed': False,
            'issue_board_track': None,
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    review_rows = list(parallel_historical_review.get('major_issue_rows', []))
    active_issue_rows = [row for row in review_rows if str(row.get('status')) in _ACTIVE_STATUSES]
    main_packets = list(parallel_coupled_launch.get('coupled_start_packets', []))
    shadow_packets = list(parallel_coupled_launch.get('shadow_closeout_packets', []))

    route_groups: List[Dict[str, Any]] = []
    routed_issue_ids = set()

    main_issue_ids = [
        str(row.get('issue_id'))
        for row in review_rows
        if str(row.get('lane')) == routing_rules['main_parallel_lane'] and str(row.get('status')) != 'resolved'
    ]
    shadow_issue_ids = [
        str(row.get('issue_id'))
        for row in review_rows
        if str(row.get('lane')) == routing_rules['shadow_closeout_lane'] and str(row.get('status')) != 'resolved'
    ]

    if main_packets or main_issue_ids:
        routed_issue_ids.update(main_issue_ids)
        route_groups.append({
            'group_id': f"{group_rules['route_board_prefix']}_main",
            'group_type': group_rules['main_parallel_group'],
            'lane': routing_rules['main_parallel_lane'],
            'issue_ids': main_issue_ids,
            'packet_ids': [str(packet.get('packet_id')) for packet in main_packets],
            'group_state': 'parallel-problem-routed',
            'reason': '把 active 主问题先挂到并行主板上，继续沿着 launch surface 推进，而不是回退成单线深挖。',
        })

    if shadow_packets or shadow_issue_ids:
        routed_issue_ids.update(shadow_issue_ids)
        route_groups.append({
            'group_id': f"{group_rules['route_board_prefix']}_shadow",
            'group_type': group_rules['shadow_closeout_group'],
            'lane': routing_rules['shadow_closeout_lane'],
            'issue_ids': shadow_issue_ids,
            'packet_ids': [str(packet.get('packet_id')) for packet in shadow_packets],
            'group_state': 'shadow-closeout-routed',
            'reason': '把信息链残差继续保留在 shadow route，不让它抢占主并行问题板。',
        })

    if not active_issue_rows:
        route_groups.append({
            'group_id': f"{group_rules['route_board_prefix']}_archive",
            'group_type': group_rules['resolved_archive_group'],
            'lane': routing_rules['resolved_archive_lane'],
            'issue_ids': [str(row.get('issue_id')) for row in review_rows],
            'packet_ids': [],
            'group_state': 'archive-routed',
            'reason': '该 case 已对齐，仅需保留在归档 lane。',
        })

    active_issue_ids = {str(row.get('issue_id')) for row in active_issue_rows}
    if not active_issue_ids:
        route_coverage = 1.0
    else:
        route_coverage = round(len(active_issue_ids & routed_issue_ids) / max(len(active_issue_ids), 1), 6)

    all_major_problem_routes_defined = route_coverage >= 1.0 and bool(route_groups)
    can_execute_parallel_problem_board = bool(parallel_coupled_launch.get('can_launch_parallel_coupling', False))
    shadow_route_governed = bool(shadow_packets) and any(group['group_type'] == group_rules['shadow_closeout_group'] for group in route_groups)
    serial_deep_dive_forbidden = bool(parallel_coupled_launch.get('serial_deep_dive_forbidden', routing_rules.get('forbid_serial_deep_dive_before_parallel_issue_routing', True)))
    serial_deep_dive_exception_required = bool(parallel_coupled_launch.get('serial_deep_dive_exception_required', False))

    if active_issue_ids:
        if can_execute_parallel_problem_board and shadow_route_governed:
            route_state = 'active-hard-case-routed-with-shadow-governance'
        elif can_execute_parallel_problem_board:
            route_state = 'active-hard-case-routed-main-only'
        else:
            route_state = 'active-issues-organized-but-not-startable'
    else:
        route_state = 'archive-only-routed'

    release_blockers = list(parallel_coupled_launch.get('release_blockers', []))
    if route_coverage < 1.0:
        release_blockers.append('parallel_issue_route_coverage_incomplete')

    issue_board_track = {
        'track': 'parallel_issue_routing_v235',
        'stimulus_name': stimulus_name,
        'route_state': route_state,
        'route_group_count': len(route_groups),
        'parallel_issue_route_coverage': route_coverage,
        'main_parallel_packet_ids': [str(packet.get('packet_id')) for packet in main_packets],
        'shadow_packet_ids': [str(packet.get('packet_id')) for packet in shadow_packets],
        'reason': '把已完成初步回测整理的问题真正分流到并行处理板，先完成路由，再谈是否需要更深例外。',
    }

    return {
        'version': reg['version'],
        'parallel_issue_routing_required': True,
        'historical_case_tracked': True,
        'route_state': route_state,
        'route_groups': route_groups,
        'parallel_issue_route_coverage': route_coverage,
        'all_major_problem_routes_defined': all_major_problem_routes_defined,
        'can_execute_parallel_problem_board': can_execute_parallel_problem_board,
        'active_parallel_problem_count': len(active_issue_rows),
        'main_parallel_packet_count': len(main_packets),
        'shadow_packet_count': len(shadow_packets),
        'serial_deep_dive_forbidden': serial_deep_dive_forbidden,
        'serial_deep_dive_exception_required': serial_deep_dive_exception_required,
        'shadow_route_governed': shadow_route_governed,
        'issue_board_track': issue_board_track,
        'release_blockers': release_blockers,
        'plain_summary': reg['simple_summary'],
    }



def build_parallel_issue_routing_suite(
    case_routes: Dict[str, Dict[str, Any]],
    historical_review_suite: Dict[str, Any],
) -> Dict[str, Any]:
    tracked_cases = {name: item for name, item in case_routes.items() if item.get('historical_case_tracked')}
    tracked_count = len(tracked_cases)
    routed_case_count = sum(1 for item in tracked_cases.values() if float(item.get('parallel_issue_route_coverage', 0.0)) >= 1.0)
    active_routed_case_count = sum(1 for item in tracked_cases.values() if int(item.get('active_parallel_problem_count', 0)) > 0)
    archive_case_count = sum(1 for item in tracked_cases.values() if str(item.get('route_state')) == 'archive-only-routed')
    suite_parallel_route_coverage = round(routed_case_count / max(tracked_count, 1), 6)
    total_route_groups = sum(len(item.get('route_groups', [])) for item in tracked_cases.values())
    serial_exception_case_count = sum(1 for item in tracked_cases.values() if item.get('serial_deep_dive_exception_required'))

    suite_state = 'parallel-issue-routing-incomplete'
    if (
        tracked_count
        and suite_parallel_route_coverage >= 1.0
        and historical_review_suite.get('initial_backtest_coverage', 0.0) >= 1.0
        and serial_exception_case_count == 0
    ):
        suite_state = 'all-major-issues-routed-for-parallel-handling'

    return {
        'tracked_case_count': tracked_count,
        'routed_case_count': routed_case_count,
        'active_routed_case_count': active_routed_case_count,
        'archive_case_count': archive_case_count,
        'suite_parallel_route_coverage': suite_parallel_route_coverage,
        'total_route_groups': total_route_groups,
        'historical_review_active_case_count': int(historical_review_suite.get('active_case_count', 0)),
        'serial_exception_case_count': serial_exception_case_count,
        'suite_state': suite_state,
        'reason': '先把所有主要问题分流到受治理的并行处理板，再决定是否存在任何必须申请的串行例外。',
    }
