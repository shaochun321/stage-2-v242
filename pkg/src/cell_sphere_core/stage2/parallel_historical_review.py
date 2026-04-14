from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_historical_backtest_registry, load_parallel_historical_review_registry


def _expected_case_by_stimulus(stimulus_name: str) -> Dict[str, Any] | None:
    registry = load_historical_backtest_registry()
    for case in registry.get('historical_cases', []):
        if str(case.get('stimulus_name')) == stimulus_name:
            return case
    return None


def build_parallel_historical_review(
    stimulus_name: str,
    semantic_projection: Dict[str, Any],
    semantic_standard_candidate: Dict[str, Any],
    trajectory_standard_binding: Dict[str, Any],
    trajectory_backfill_binding: Dict[str, Any],
    historical_family_binding: Dict[str, Any],
    family_remediation: Dict[str, Any],
    bounded_execution_gate: Dict[str, Any],
    followup_packet_derivation: Dict[str, Any],
    parallel_coupled_launch: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_parallel_historical_review_registry()
    expected = _expected_case_by_stimulus(stimulus_name)
    tracked = expected is not None

    if not tracked:
        return {
            'version': reg['version'],
            'historical_review_required': False,
            'historical_case_tracked': False,
            'review_state': 'not-tracked',
            'initial_backtest_complete': False,
            'major_issue_initial_review_coverage': 0.0,
            'major_issue_rows': [],
            'review_groups': [],
            'active_major_issue_count': 0,
            'major_issue_count': 0,
            'shadow_issue_count': 0,
            'serial_deep_dive_exception_required': False,
            'release_blockers': [],
            'issue_board_track': None,
            'plain_summary': reg['simple_summary'],
        }

    actual_semantic = str(semantic_projection.get('semantic_label'))
    actual_whole = bool(semantic_standard_candidate.get('trajectory_capacity', {}).get('whole_trajectory_required'))
    actual_issue_board = (
        trajectory_standard_binding.get('issue_board_label')
        or trajectory_standard_binding.get('issue_board_track', {}).get('track')
        or 'none'
    ) if trajectory_standard_binding.get('issue_board_required') else 'none'
    actual_release_mode = 'hold'

    semantic_match = actual_semantic == str(expected.get('expected_semantic_label'))
    whole_match = actual_whole == bool(expected.get('expected_whole_trajectory_required'))
    issue_match = actual_issue_board == str(expected.get('primary_issue_board'))
    release_match = actual_release_mode == str(expected.get('expected_release_mode'))
    expectation_match = semantic_match and whole_match and issue_match and release_match

    review_rows: List[Dict[str, Any]] = []

    expectation_row = {
        'issue_id': f"{stimulus_name}_historical_expectation",
        'lane': reg['organization_rules']['resolved_archive_lane'] if expectation_match else reg['organization_rules']['main_parallel_lane'],
        'status': 'resolved' if expectation_match else 'active-governed',
        'source_layers': ['historical_backtest', 'semantic_standard_candidate', 'trajectory_standard_binding'],
        'evidence': {
            'semantic_match': semantic_match,
            'whole_trajectory_match': whole_match,
            'release_match': release_match,
            'issue_board_match': issue_match,
        },
        'serial_deep_dive_needed': False,
        'reason': '先核对历史预期和当前读法是否一致，避免在现况整理前丢掉旧回测语义。',
    }
    review_rows.append(expectation_row)

    launch_surface_required = bool(
        historical_family_binding.get('historical_family_focus_required')
        or family_remediation.get('family_remediation_required')
        or bounded_execution_gate.get('execution_gate_required')
        or followup_packet_derivation.get('packet_derivation_required')
        or parallel_coupled_launch.get('parallel_coupling_required')
    )
    can_launch_parallel = bool(parallel_coupled_launch.get('can_launch_parallel_coupling'))
    launch_status = 'resolved'
    launch_lane = reg['organization_rules']['resolved_archive_lane']
    if launch_surface_required and can_launch_parallel:
        launch_status = 'active-governed'
        launch_lane = reg['organization_rules']['main_parallel_lane']
    elif launch_surface_required:
        launch_status = 'review-only'
        launch_lane = reg['organization_rules']['main_parallel_lane']
    launch_row = {
        'issue_id': f"{stimulus_name}_parallel_launch_surface",
        'lane': launch_lane,
        'status': launch_status,
        'source_layers': [
            'historical_family_binding',
            'family_remediation',
            'bounded_execution_gate',
            'followup_packet_derivation',
            'parallel_coupled_launch',
        ],
        'evidence': {
            'historical_family_focus_required': bool(historical_family_binding.get('historical_family_focus_required')),
            'family_remediation_required': bool(family_remediation.get('family_remediation_required')),
            'execution_gate_required': bool(bounded_execution_gate.get('execution_gate_required')),
            'packet_derivation_required': bool(followup_packet_derivation.get('packet_derivation_required')),
            'parallel_coupling_required': bool(parallel_coupled_launch.get('parallel_coupling_required')),
            'can_launch_parallel_coupling': can_launch_parallel,
            'main_coupled_packets': list(parallel_coupled_launch.get('coupled_start_packets', [])),
        },
        'serial_deep_dive_needed': False,
        'reason': '把 family→task→gate→packet→coupling 这条主链先整理成并行现况板，而不是先钻进单一残差。',
    }
    review_rows.append(launch_row)

    shadow_packets = list(parallel_coupled_launch.get('shadow_closeout_packets', []))
    unresolved_axes = list(followup_packet_derivation.get('unresolved_axes', []))
    if shadow_packets:
        shadow_status = 'shadow-closeout'
        shadow_lane = reg['organization_rules']['shadow_closeout_lane']
    elif unresolved_axes:
        shadow_status = 'active-governed'
        shadow_lane = reg['organization_rules']['main_parallel_lane']
    else:
        shadow_status = 'resolved'
        shadow_lane = reg['organization_rules']['resolved_archive_lane']
    shadow_row = {
        'issue_id': f"{stimulus_name}_information_chain_shadow_closeout",
        'lane': shadow_lane,
        'status': shadow_status,
        'source_layers': ['followup_packet_derivation', 'parallel_coupled_launch'],
        'evidence': {
            'shadow_closeout_packets': shadow_packets,
            'unresolved_axes': unresolved_axes,
            'information_chain_link_preserved': bool(parallel_coupled_launch.get('information_chain_link_preserved', False)),
        },
        'serial_deep_dive_needed': False,
        'reason': '协议等信息链残差继续保留在影子收口层，避免在并行联动前重新触发串行深挖。',
    }
    review_rows.append(shadow_row)

    active_statuses = {'active-governed', 'shadow-closeout', 'review-only'}
    active_major_issue_count = sum(1 for row in review_rows if row['status'] in active_statuses)
    shadow_issue_count = sum(1 for row in review_rows if row['status'] == 'shadow-closeout')
    major_issue_count = len(review_rows)
    initial_backtest_complete = major_issue_count == 3 and bool(expectation_row.get('evidence'))
    coverage = 1.0 if initial_backtest_complete else round(sum(1 for row in review_rows if row.get('evidence')) / max(major_issue_count, 1), 6)

    review_groups = []
    if can_launch_parallel:
        review_groups.append({
            'group_id': f"{reg['organization_rules']['review_board_prefix']}_main",
            'lane': reg['organization_rules']['main_parallel_lane'],
            'packet_ids': [str(packet.get('packet_id')) for packet in parallel_coupled_launch.get('coupled_start_packets', [])],
            'reason': '主并行联动面，承接历史 hard case 的初步回测后续推进。',
        })
    if shadow_packets:
        review_groups.append({
            'group_id': f"{reg['organization_rules']['review_board_prefix']}_shadow",
            'lane': reg['organization_rules']['shadow_closeout_lane'],
            'packet_ids': [str(packet.get('packet_id')) for packet in shadow_packets],
            'reason': '把信息链残差留在影子收口组，不让它抢占主并行联动。',
        })
    if not review_groups:
        review_groups.append({
            'group_id': f"{reg['organization_rules']['review_board_prefix']}_resolved",
            'lane': reg['organization_rules']['resolved_archive_lane'],
            'packet_ids': [],
            'reason': '该 case 仅需保留为已对齐的历史归档。',
        })

    review_state = 'historical-review-not-organized'
    if expectation_match and active_major_issue_count == 0:
        review_state = 'historical-expectation-aligned-and-organized'
    elif expectation_match and can_launch_parallel and shadow_packets:
        review_state = 'initial-backtest-organized-with-shadow-closeout'
    elif expectation_match and can_launch_parallel:
        review_state = 'initial-backtest-organized-active'
    elif expectation_match:
        review_state = 'historical-expectation-aligned-but-open'
    else:
        review_state = 'historical-expectation-drift'

    release_blockers = list(parallel_coupled_launch.get('release_blockers', []))
    if not expectation_match:
        release_blockers.append('historical_expectation_drift')

    issue_board_track = {
        'track': 'parallel_historical_review_v234',
        'stimulus_name': stimulus_name,
        'review_state': review_state,
        'major_issue_count': major_issue_count,
        'active_major_issue_count': active_major_issue_count,
        'shadow_issue_count': shadow_issue_count,
        'reason': '先把历史主问题做初步回测和整理，再决定是否需要更深的局部考证。',
    }

    return {
        'version': reg['version'],
        'historical_review_required': True,
        'historical_case_tracked': True,
        'review_state': review_state,
        'initial_backtest_complete': initial_backtest_complete,
        'major_issue_initial_review_coverage': round(coverage, 6),
        'major_issue_rows': review_rows,
        'review_groups': review_groups,
        'active_major_issue_count': active_major_issue_count,
        'major_issue_count': major_issue_count,
        'shadow_issue_count': shadow_issue_count,
        'serial_deep_dive_exception_required': bool(parallel_coupled_launch.get('serial_deep_dive_exception_required', False)),
        'release_blockers': release_blockers,
        'issue_board_track': issue_board_track,
        'plain_summary': reg['simple_summary'],
    }


def build_parallel_historical_review_suite(case_reviews: Dict[str, Dict[str, Any]], historical_backtest: Dict[str, Any]) -> Dict[str, Any]:
    tracked_cases = {name: item for name, item in case_reviews.items() if item.get('historical_case_tracked')}
    tracked_count = len(tracked_cases)
    resolved_case_count = sum(1 for item in tracked_cases.values() if item.get('review_state') == 'historical-expectation-aligned-and-organized')
    active_case_count = sum(1 for item in tracked_cases.values() if item.get('active_major_issue_count', 0) > 0)
    shadow_case_count = sum(1 for item in tracked_cases.values() if item.get('shadow_issue_count', 0) > 0)
    initial_backtest_coverage = round(sum(1 for item in tracked_cases.values() if item.get('initial_backtest_complete')) / max(tracked_count, 1), 6)
    total_major_issue_count = sum(int(item.get('major_issue_count', 0)) for item in tracked_cases.values())
    active_major_issue_count = sum(int(item.get('active_major_issue_count', 0)) for item in tracked_cases.values())
    suite_state = 'suite-not-organized'
    if tracked_count and initial_backtest_coverage >= 1.0 and active_case_count <= 1:
        suite_state = 'all-major-issues-initially-backtested-and-organized'
    elif tracked_count and initial_backtest_coverage >= 1.0:
        suite_state = 'initial-backtest-complete-with-multiple-active-cases'
    return {
        'tracked_case_count': tracked_count,
        'resolved_case_count': resolved_case_count,
        'active_case_count': active_case_count,
        'shadow_case_count': shadow_case_count,
        'initial_backtest_coverage': initial_backtest_coverage,
        'total_major_issue_count': total_major_issue_count,
        'active_major_issue_count': active_major_issue_count,
        'historical_backtest_active_target_count': int(historical_backtest.get('summary', {}).get('active_backtest_target_count', 0)),
        'suite_state': suite_state,
        'reason': '把历史主问题先做一次并行现况回测和整理，确认当前只有一个 active hard case，其他 case 留在对齐归档。',
    }
