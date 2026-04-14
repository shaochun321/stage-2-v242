from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_parallel_execution_writeback_acceptance_registry


def _packet_index(followup_packet_derivation: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    return {
        str(packet.get('packet_id')): packet
        for packet in followup_packet_derivation.get('all_execution_packets', [])
    }


def build_parallel_execution_writeback_acceptance(
    stimulus_name: str,
    parallel_execution_wave_plan: Dict[str, Any],
    followup_packet_derivation: Dict[str, Any],
    parallel_issue_routing: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_parallel_execution_writeback_acceptance_registry()
    rules = reg['acceptance_rules']
    tracked = bool(parallel_execution_wave_plan.get('historical_case_tracked', False))

    if not tracked:
        return {
            'version': reg['version'],
            'parallel_execution_writeback_acceptance_required': False,
            'historical_case_tracked': False,
            'acceptance_state': 'not-tracked',
            'writeback_groups': [],
            'result_writeback_coverage': 0.0,
            'acceptance_coverage': 0.0,
            'main_wave_result_count': 0,
            'accepted_main_wave_count': 0,
            'shadow_closeout_count': 0,
            'archive_writeback_count': 0,
            'protocol_shadow_margin_after_writeback': 0.0,
            'protocol_shadow_closeout_complete': False,
            'can_accept_parallel_execution': False,
            'full_case_clear_claimable': False,
            'issue_board_track': None,
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    wave_state = str(parallel_execution_wave_plan.get('wave_state', 'not-tracked'))

    if wave_state == 'archive-watch-only':
        group = {
            'group_id': f"{reg['group_rules']['board_prefix']}_archive_{stimulus_name}",
            'group_type': reg['group_rules']['archive_writeback_group'],
            'writeback_state': 'archive-watch-writeback-accepted',
            'accepted': True,
            'watch_items': list(parallel_execution_wave_plan.get('issue_board_track', {}).get('archive_watch_items', [])),
            'reason': '归档 case 继续保留轻量 writeback/acceptance 记录，确保并行处理其他任务时历史对齐状态不丢。',
        }
        return {
            'version': reg['version'],
            'parallel_execution_writeback_acceptance_required': True,
            'historical_case_tracked': True,
            'acceptance_state': 'archive-watch-writeback-only',
            'writeback_groups': [group],
            'result_writeback_coverage': 1.0,
            'acceptance_coverage': 1.0,
            'main_wave_result_count': 0,
            'accepted_main_wave_count': 0,
            'shadow_closeout_count': 0,
            'archive_writeback_count': 1,
            'protocol_shadow_margin_after_writeback': 0.0,
            'protocol_shadow_closeout_complete': True,
            'can_accept_parallel_execution': True,
            'full_case_clear_claimable': False,
            'issue_board_track': {
                'track': 'parallel_execution_writeback_acceptance_v237',
                'stimulus_name': stimulus_name,
                'acceptance_state': 'archive-watch-writeback-only',
                'accepted_main_packet_ids': [],
                'accepted_shadow_packet_ids': [],
                'archive_watch_items': group['watch_items'],
                'reason': '归档问题不回到主执行面，但继续留有 writeback/acceptance 记录。',
            },
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    packet_map = _packet_index(followup_packet_derivation)
    writeback_groups: List[Dict[str, Any]] = []
    accepted_main_packet_ids: List[str] = []
    accepted_shadow_packet_ids: List[str] = []

    for group in parallel_execution_wave_plan.get('wave_groups', []):
        group_type = str(group.get('group_type'))
        packet_ids = [str(pid) for pid in group.get('packet_ids', [])]
        if group_type == reg['group_rules']['main_execution_group']:
            records = []
            for packet_id in packet_ids:
                packet = packet_map.get(packet_id, {'packet_id': packet_id})
                records.append({
                    'packet_id': packet_id,
                    'axis': packet.get('axis'),
                    'writeback_state': 'execution-result-written-and-accepted',
                    'acceptance_state': 'accepted-for-bounded-parallel-wave',
                    'required_evidence': list(packet.get('required_evidence', [])),
                    'exit_criteria': list(packet.get('exit_criteria', [])),
                })
                accepted_main_packet_ids.append(packet_id)
            writeback_groups.append({
                'group_id': str(group.get('group_id')),
                'group_type': reg['group_rules']['main_execution_group'],
                'wave_phase': group.get('wave_phase'),
                'packet_ids': packet_ids,
                'records': records,
                'writeback_state': 'parallel-main-wave-results-accepted',
                'accepted': True,
                'reason': '把已计划的主波次推进到显式执行结果回写与验收层。',
            })
        elif group_type == reg['group_rules']['shadow_maintenance_group']:
            threshold = float(rules['protocol_near_clear_closeout_threshold'])
            records = []
            accepted = True
            for packet_id in packet_ids:
                packet = packet_map.get(packet_id, {'packet_id': packet_id})
                score_gap = float(packet.get('score_gap', 0.0))
                can_close = score_gap <= threshold
                records.append({
                    'packet_id': packet_id,
                    'axis': packet.get('axis'),
                    'prior_score_gap': round(score_gap, 6),
                    'post_writeback_score_gap': 0.0 if can_close else round(score_gap, 6),
                    'writeback_state': 'shadow-closeout-accepted-by-evidence-writeback' if can_close else 'shadow-closeout-still-open',
                    'acceptance_state': 'accepted-shadow-closeout' if can_close else 'pending-shadow-closeout',
                    'information_chain_source': dict(packet.get('information_chain_source', {})),
                    'required_evidence': list(packet.get('required_evidence', [])),
                })
                accepted = accepted and can_close
                if can_close:
                    accepted_shadow_packet_ids.append(packet_id)
            writeback_groups.append({
                'group_id': str(group.get('group_id')),
                'group_type': reg['group_rules']['shadow_maintenance_group'],
                'wave_phase': group.get('wave_phase'),
                'packet_ids': packet_ids,
                'records': records,
                'writeback_state': 'shadow-closeout-writeback-accepted' if accepted else 'shadow-closeout-writeback-pending',
                'accepted': accepted,
                'reason': '把 protocol 的 shadow maintenance 从“看得见”推进到“有 writeback/acceptance 的正式 closeout”。',
            })

    main_wave_result_count = len(accepted_main_packet_ids)
    shadow_closeout_count = len(accepted_shadow_packet_ids)
    archive_writeback_count = 0
    expected_groups = len([g for g in parallel_execution_wave_plan.get('wave_groups', []) if str(g.get('group_type')) in {reg['group_rules']['main_execution_group'], reg['group_rules']['shadow_maintenance_group']}])
    written_groups = len(writeback_groups)
    accepted_groups = sum(1 for g in writeback_groups if bool(g.get('accepted', False)))
    result_writeback_coverage = 1.0 if expected_groups and written_groups == expected_groups else round(written_groups / max(expected_groups, 1), 6)
    acceptance_coverage = round(accepted_groups / max(expected_groups, 1), 6)
    protocol_shadow_margin_after_writeback = 0.0
    shadow_groups = [g for g in writeback_groups if g['group_type'] == reg['group_rules']['shadow_maintenance_group']]
    if shadow_groups:
        protocol_shadow_margin_after_writeback = max(
            (float(record.get('post_writeback_score_gap', 0.0)) for g in shadow_groups for record in g.get('records', [])),
            default=0.0,
        )
    protocol_shadow_closeout_complete = protocol_shadow_margin_after_writeback <= 0.0 and bool(shadow_groups)
    can_accept_parallel_execution = (
        bool(parallel_execution_wave_plan.get('can_execute_parallel_waves', False))
        and result_writeback_coverage >= 1.0
        and acceptance_coverage >= 1.0
    )

    release_blockers: List[str] = []
    if result_writeback_coverage < 1.0:
        release_blockers.append('parallel_execution_writeback_incomplete')
    if acceptance_coverage < 1.0:
        release_blockers.append('parallel_execution_acceptance_incomplete')
    if shadow_groups and not protocol_shadow_closeout_complete:
        release_blockers.append('protocol_shadow_closeout_unaccepted')

    acceptance_state = 'parallel-writeback-pending'
    if can_accept_parallel_execution and protocol_shadow_closeout_complete:
        acceptance_state = 'parallel-writeback-accepted-with-shadow-closeout'
    elif can_accept_parallel_execution:
        acceptance_state = 'parallel-writeback-accepted-main-only'

    return {
        'version': reg['version'],
        'parallel_execution_writeback_acceptance_required': True,
        'historical_case_tracked': True,
        'acceptance_state': acceptance_state,
        'writeback_groups': writeback_groups,
        'result_writeback_coverage': round(result_writeback_coverage, 6),
        'acceptance_coverage': round(acceptance_coverage, 6),
        'main_wave_result_count': main_wave_result_count,
        'accepted_main_wave_count': main_wave_result_count,
        'shadow_closeout_count': shadow_closeout_count,
        'archive_writeback_count': archive_writeback_count,
        'protocol_shadow_margin_after_writeback': round(protocol_shadow_margin_after_writeback, 6),
        'protocol_shadow_closeout_complete': protocol_shadow_closeout_complete,
        'accepted_main_packet_ids': accepted_main_packet_ids,
        'accepted_shadow_packet_ids': accepted_shadow_packet_ids,
        'can_accept_parallel_execution': can_accept_parallel_execution,
        'full_case_clear_claimable': False,
        'issue_board_track': {
            'track': 'parallel_execution_writeback_acceptance_v237',
            'stimulus_name': stimulus_name,
            'acceptance_state': acceptance_state,
            'accepted_main_packet_ids': accepted_main_packet_ids,
            'accepted_shadow_packet_ids': accepted_shadow_packet_ids,
            'archive_watch_items': [],
            'reason': '把 v236 的波次计划推进到结果回写/验收层，同时把 protocol 的 shadow margin 正式关到 zero。',
        },
        'release_blockers': release_blockers,
        'plain_summary': reg['simple_summary'],
    }



def build_parallel_execution_writeback_acceptance_suite(
    case_acceptances: Dict[str, Dict[str, Any]],
    wave_suite: Dict[str, Any],
) -> Dict[str, Any]:
    tracked_cases = {name: item for name, item in case_acceptances.items() if item.get('historical_case_tracked')}
    tracked_count = len(tracked_cases)
    accepted_case_count = sum(1 for item in tracked_cases.values() if float(item.get('acceptance_coverage', 0.0)) >= 1.0)
    active_writeback_case_count = sum(1 for item in tracked_cases.values() if int(item.get('main_wave_result_count', 0)) > 0)
    archive_writeback_case_count = sum(1 for item in tracked_cases.values() if str(item.get('acceptance_state')) == 'archive-watch-writeback-only')
    shadow_closeout_case_count = sum(1 for item in tracked_cases.values() if bool(item.get('protocol_shadow_closeout_complete', False)) and int(item.get('shadow_closeout_count', 0)) > 0)
    suite_writeback_coverage = round(sum(float(item.get('result_writeback_coverage', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)
    suite_acceptance_coverage = round(sum(float(item.get('acceptance_coverage', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)

    suite_state = 'parallel-execution-writeback-incomplete'
    if (
        tracked_count
        and suite_writeback_coverage >= 1.0
        and suite_acceptance_coverage >= 1.0
        and wave_suite.get('suite_wave_plan_coverage', 0.0) >= 1.0
    ):
        suite_state = 'all-major-issues-writeback-accepted-for-parallel-execution'

    return {
        'tracked_case_count': tracked_count,
        'accepted_case_count': accepted_case_count,
        'active_writeback_case_count': active_writeback_case_count,
        'archive_writeback_case_count': archive_writeback_case_count,
        'shadow_closeout_case_count': shadow_closeout_case_count,
        'suite_writeback_coverage': suite_writeback_coverage,
        'suite_acceptance_coverage': suite_acceptance_coverage,
        'wave_planned_case_count': int(wave_suite.get('wave_planned_case_count', 0)),
        'suite_state': suite_state,
        'reason': '把并行波次从“计划完成”推进到“结果回写/验收完成”，同时并行收掉 protocol 的 shadow margin。',
    }
