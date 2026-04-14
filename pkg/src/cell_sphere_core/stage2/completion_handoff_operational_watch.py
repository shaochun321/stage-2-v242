from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_completion_handoff_operational_watch_registry


def _archive_handoff_watch(stimulus_name: str, archive_watch_items: List[str]) -> List[Dict[str, Any]]:
    return [
        {
            'watch_id': f'archive_handoff_watch::{stimulus_name}',
            'watch_type': 'archive_watch_handoff',
            'applies_to': stimulus_name,
            'status': 'sealed',
            'payload': {'archive_watch_items': archive_watch_items},
        }
    ]


def _active_handoff_watch(accepted_main_packet_ids: List[str], accepted_shadow_packet_ids: List[str], record_id: str | None) -> List[Dict[str, Any]]:
    watch_items: List[Dict[str, Any]] = []
    for packet_id in accepted_main_packet_ids:
        watch_items.append({
            'watch_id': f'mainline_handoff_watch::{packet_id}',
            'watch_type': 'accepted_main_packet_watch',
            'applies_to': packet_id,
            'status': 'active-stable',
            'payload': {'packet_id': packet_id, 'record_id': record_id},
        })
    for packet_id in accepted_shadow_packet_ids:
        watch_items.append({
            'watch_id': f'shadow_handoff_watch::{packet_id}',
            'watch_type': 'accepted_shadow_packet_watch',
            'applies_to': packet_id,
            'status': 'active-stable',
            'payload': {'packet_id': packet_id, 'record_id': record_id},
        })
    return watch_items


def build_completion_handoff_operational_watch(
    stimulus_name: str,
    mainline_completion_robustness_validation: Dict[str, Any],
    governed_case_record_archive: Dict[str, Any],
    event_driven_replay_ledger: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_completion_handoff_operational_watch_registry()
    tracked = bool(governed_case_record_archive.get('historical_case_tracked', False))
    if not tracked:
        return {
            'version': reg['version'],
            'completion_handoff_operational_watch_required': False,
            'historical_case_tracked': False,
            'handoff_state': 'not-tracked',
            'handoff_completion_score': 0.0,
            'operational_watch_coverage': 0.0,
            'maintenance_watch_coverage': 0.0,
            'handoff_ready': False,
            'operational_watch_stable': False,
            'mainline_reopen_required': False,
            'watch_items': [],
            'accepted_record_handoff_recorded': False,
            'issue_board_track': None,
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    record_state = str(governed_case_record_archive.get('record_state', 'not-tracked'))
    replay_stable = float(event_driven_replay_ledger.get('replay_stability_score', 0.0)) >= 1.0 and not bool(event_driven_replay_ledger.get('replay_open_required', False))
    record_id = governed_case_record_archive.get('case_record', {}).get('record_id')

    if record_state == 'archive-watch-recorded':
        archive_watch_items = list(governed_case_record_archive.get('case_record', {}).get('archive_watch_items', []))
        watch_items = _archive_handoff_watch(stimulus_name, archive_watch_items)
        return {
            'version': reg['version'],
            'completion_handoff_operational_watch_required': True,
            'historical_case_tracked': True,
            'handoff_state': 'archive-watch-handoff-sealed',
            'handoff_completion_score': 1.0,
            'operational_watch_coverage': 1.0,
            'maintenance_watch_coverage': 1.0,
            'handoff_ready': True,
            'operational_watch_stable': True,
            'mainline_reopen_required': False,
            'watch_items': watch_items,
            'archive_handoff_count': len(watch_items),
            'active_handoff_count': 0,
            'accepted_record_handoff_recorded': True,
            'issue_board_track': {
                'track': 'completion_handoff_operational_watch_v241',
                'stimulus_name': stimulus_name,
                'handoff_state': 'archive-watch-handoff-sealed',
                'reason': '归档 case 进入 handoff/watch 面，但仍保持 archive-watch 隔离，不回流到 active mainline。',
            },
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    mainline_completed = bool(mainline_completion_robustness_validation.get('mainline_completed', False))
    robustness_validated = bool(mainline_completion_robustness_validation.get('robustness_validated', False))
    main_reopen_required = bool(mainline_completion_robustness_validation.get('mainline_reopen_required', False))
    accepted_main_packet_ids = list(mainline_completion_robustness_validation.get('accepted_main_packet_ids', []))
    accepted_shadow_packet_ids = list(mainline_completion_robustness_validation.get('accepted_shadow_packet_ids', []))
    accepted_record_handoff_recorded = bool(governed_case_record_archive.get('packet_acceptance_recorded', False)) and bool(governed_case_record_archive.get('case_record_publishable', False))
    watch_items = _active_handoff_watch(accepted_main_packet_ids, accepted_shadow_packet_ids, record_id)
    handoff_ready = mainline_completed and robustness_validated and replay_stable and accepted_record_handoff_recorded
    operational_watch_stable = handoff_ready and len(watch_items) >= 3 and int(event_driven_replay_ledger.get('new_coupling_evidence_count', 0)) == 0
    handoff_state = 'mainline-handoff-pending'
    if handoff_ready and operational_watch_stable:
        handoff_state = 'mainline-handoff-sealed-and-operationally-watched'
    elif handoff_ready:
        handoff_state = 'mainline-handoff-ready-watch-pending'

    return {
        'version': reg['version'],
        'completion_handoff_operational_watch_required': True,
        'historical_case_tracked': True,
        'handoff_state': handoff_state,
        'handoff_completion_score': 1.0 if handoff_ready else 0.66,
        'operational_watch_coverage': 1.0 if operational_watch_stable else 0.66,
        'maintenance_watch_coverage': 1.0 if len(watch_items) >= 3 else 0.66 if watch_items else 0.0,
        'handoff_ready': handoff_ready,
        'operational_watch_stable': operational_watch_stable,
        'mainline_reopen_required': main_reopen_required,
        'watch_items': watch_items,
        'archive_handoff_count': 0,
        'active_handoff_count': len(watch_items),
        'accepted_record_handoff_recorded': accepted_record_handoff_recorded,
        'accepted_main_packet_ids': accepted_main_packet_ids,
        'accepted_shadow_packet_ids': accepted_shadow_packet_ids,
        'issue_board_track': {
            'track': 'completion_handoff_operational_watch_v241',
            'stimulus_name': stimulus_name,
            'handoff_state': handoff_state,
            'accepted_main_packet_ids': accepted_main_packet_ids,
            'accepted_shadow_packet_ids': accepted_shadow_packet_ids,
            'reason': '把已完成且已鲁棒验证的主线结果封板为 handoff/watch 面，继续并行监控，但不重开主线。',
        },
        'release_blockers': [] if operational_watch_stable else ['operational_watch_not_stable'],
        'plain_summary': reg['simple_summary'],
    }



def build_completion_handoff_operational_watch_suite(
    case_handoffs: Dict[str, Dict[str, Any]],
    validation_suite: Dict[str, Any],
) -> Dict[str, Any]:
    tracked_cases = {name: item for name, item in case_handoffs.items() if item.get('historical_case_tracked')}
    tracked_count = len(tracked_cases)
    handoff_ready_case_count = sum(1 for item in tracked_cases.values() if bool(item.get('handoff_ready', False)))
    watch_stable_case_count = sum(1 for item in tracked_cases.values() if bool(item.get('operational_watch_stable', False)))
    active_handoff_case_count = sum(1 for item in tracked_cases.values() if int(item.get('active_handoff_count', 0)) > 0)
    archive_handoff_case_count = sum(1 for item in tracked_cases.values() if int(item.get('archive_handoff_count', 0)) > 0)
    reopened_case_count = sum(1 for item in tracked_cases.values() if bool(item.get('mainline_reopen_required', False)))
    suite_handoff_coverage = round(sum(float(item.get('handoff_completion_score', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)
    suite_operational_watch_coverage = round(sum(float(item.get('operational_watch_coverage', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)
    suite_maintenance_watch_coverage = round(sum(float(item.get('maintenance_watch_coverage', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)

    suite_state = 'completion-handoff-or-watch-incomplete'
    if tracked_count and suite_handoff_coverage >= 1.0 and suite_operational_watch_coverage >= 1.0 and suite_maintenance_watch_coverage >= 1.0 and validation_suite.get('suite_state') == 'all-major-issues-mainline-complete-and-robustness-validated':
        suite_state = 'all-major-issues-complete-and-handoff-watched'

    return {
        'tracked_case_count': tracked_count,
        'handoff_ready_case_count': handoff_ready_case_count,
        'watch_stable_case_count': watch_stable_case_count,
        'active_handoff_case_count': active_handoff_case_count,
        'archive_handoff_case_count': archive_handoff_case_count,
        'reopened_case_count': reopened_case_count,
        'suite_handoff_coverage': suite_handoff_coverage,
        'suite_operational_watch_coverage': suite_operational_watch_coverage,
        'suite_maintenance_watch_coverage': suite_maintenance_watch_coverage,
        'suite_state': suite_state,
    }
