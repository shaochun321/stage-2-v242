from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_event_driven_replay_ledger_registry


def _archive_events(stimulus_name: str, archive_watch_items: List[str]) -> List[Dict[str, Any]]:
    return [
        {
            'event_id': f'archive_watch_recorded::{stimulus_name}',
            'event_type': 'archive_watch_recorded',
            'entity_id': stimulus_name,
            'status': 'accepted',
            'payload': {'archive_watch_items': archive_watch_items},
        },
        {
            'event_id': f'archive_watch_writeback::{stimulus_name}',
            'event_type': 'archive_watch_writeback',
            'entity_id': stimulus_name,
            'status': 'accepted',
            'payload': {'archive_watch_items': archive_watch_items},
        },
        {
            'event_id': f'archive_watch_replay_check::{stimulus_name}',
            'event_type': 'archive_watch_replay_check',
            'entity_id': stimulus_name,
            'status': 'stable-no-reopen',
            'payload': {'replay_open_required': False},
        },
    ]


def _active_events(
    case_record: Dict[str, Any],
    governed_case_record_archive: Dict[str, Any],
    parallel_execution_wave_plan: Dict[str, Any],
    parallel_execution_writeback_acceptance: Dict[str, Any],
) -> List[Dict[str, Any]]:
    stimulus_name = str(case_record.get('stimulus_name'))
    events: List[Dict[str, Any]] = []
    for packet in case_record.get('accepted_packets', []):
        packet_id = str(packet.get('packet_id'))
        axis = packet.get('axis')
        events.extend([
            {
                'event_id': f'packet_accepted::{packet_id}',
                'event_type': 'packet_accepted',
                'entity_id': packet_id,
                'status': 'accepted',
                'payload': {'axis': axis, 'priority_lane': packet.get('priority_lane')},
            },
            {
                'event_id': f'packet_writeback::{packet_id}',
                'event_type': 'packet_writeback',
                'entity_id': packet_id,
                'status': 'written',
                'payload': {'axis': axis, 'source_bundle': packet.get('source_bundle')},
            },
        ])
    for group in parallel_execution_wave_plan.get('wave_groups', []):
        events.append({
            'event_id': f"wave_group::{group.get('group_id')}",
            'event_type': 'wave_group_planned',
            'entity_id': str(group.get('group_id')),
            'status': 'planned-and-governed',
            'payload': {
                'group_type': group.get('group_type'),
                'lane': group.get('lane'),
                'packet_ids': list(group.get('packet_ids', [])),
            },
        })
    events.append({
        'event_id': f'governed_record_published::{stimulus_name}',
        'event_type': 'governed_record_published',
        'entity_id': stimulus_name,
        'status': 'publishable',
        'payload': {
            'record_id': case_record.get('record_id'),
            'governed_record_coverage': governed_case_record_archive.get('governed_record_coverage'),
            'provenance_record_coverage': governed_case_record_archive.get('provenance_record_coverage'),
        },
    })
    shadow_margin = float(parallel_execution_writeback_acceptance.get('protocol_shadow_margin_after_writeback', 0.0))
    replay_open_required = shadow_margin > 0.0 or not bool(parallel_execution_writeback_acceptance.get('protocol_shadow_closeout_complete', False))
    events.append({
        'event_id': f'closeout_replay_check::{stimulus_name}',
        'event_type': 'closeout_replay_check',
        'entity_id': stimulus_name,
        'status': 'stable-no-reopen' if not replay_open_required else 'reopen-required',
        'payload': {
            'protocol_shadow_margin_after_writeback': shadow_margin,
            'replay_open_required': replay_open_required,
            'accepted_main_packet_ids': list(parallel_execution_writeback_acceptance.get('accepted_main_packet_ids', [])),
            'accepted_shadow_packet_ids': list(parallel_execution_writeback_acceptance.get('accepted_shadow_packet_ids', [])),
        },
    })
    events.append({
        'event_id': f'new_coupling_evidence::{stimulus_name}',
        'event_type': 'new_coupling_evidence',
        'entity_id': stimulus_name,
        'status': 'none-detected',
        'payload': {'count': 0, 'reopened_packet_ids': []},
    })
    return events


def build_event_driven_replay_ledger(
    stimulus_name: str,
    governed_case_record_archive: Dict[str, Any],
    parallel_execution_writeback_acceptance: Dict[str, Any],
    parallel_execution_wave_plan: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_event_driven_replay_ledger_registry()
    tracked = bool(governed_case_record_archive.get('historical_case_tracked', False))
    if not tracked:
        return {
            'version': reg['version'],
            'event_driven_replay_ledger_required': False,
            'historical_case_tracked': False,
            'ledger_state': 'not-tracked',
            'event_ledger': {},
            'event_record_coverage': 0.0,
            'replay_stability_score': 0.0,
            'closeout_replay_check_complete': False,
            'replay_open_required': False,
            'new_coupling_evidence_count': 0,
            'archive_watch_event_count': 0,
            'active_event_count': 0,
            'issue_board_track': None,
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    record_state = str(governed_case_record_archive.get('record_state', 'not-tracked'))
    if record_state == 'archive-watch-recorded':
        archive_watch_items = list(governed_case_record_archive.get('case_record', {}).get('archive_watch_items', []))
        events = _archive_events(stimulus_name, archive_watch_items)
        ledger = {
            'ledger_id': f"{reg['ledger_rules']['ledger_prefix']}_{stimulus_name}",
            'ledger_type': reg['ledger_rules']['archive_event_type'],
            'stimulus_name': stimulus_name,
            'events': events,
            'event_driven_record_policy': reg['ledger_rules']['event_driven_record_policy'],
            'replay_policy': reg['ledger_rules']['closeout_replay_policy'],
        }
        return {
            'version': reg['version'],
            'event_driven_replay_ledger_required': True,
            'historical_case_tracked': True,
            'ledger_state': 'archive-watch-event-ledgered',
            'event_ledger': ledger,
            'event_record_coverage': 1.0,
            'replay_stability_score': 1.0,
            'closeout_replay_check_complete': True,
            'replay_open_required': False,
            'new_coupling_evidence_count': 0,
            'archive_watch_event_count': len(events),
            'active_event_count': 0,
            'issue_board_track': {
                'track': 'event_driven_replay_ledger_v239',
                'stimulus_name': stimulus_name,
                'ledger_state': 'archive-watch-event-ledgered',
                'replay_open_required': False,
                'reason': '归档 case 也进入事件驱动账本，但只保留轻量 watch/writeback/replay-check 事件。',
            },
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    case_record = dict(governed_case_record_archive.get('case_record', {}))
    events = _active_events(case_record, governed_case_record_archive, parallel_execution_wave_plan, parallel_execution_writeback_acceptance)
    replay_event = next(event for event in events if event['event_type'] == 'closeout_replay_check')
    coupling_event = next(event for event in events if event['event_type'] == 'new_coupling_evidence')
    replay_open_required = bool(replay_event['payload'].get('replay_open_required', False))
    new_coupling_evidence_count = int(coupling_event['payload'].get('count', 0))
    event_record_coverage = 1.0 if governed_case_record_archive.get('case_record_publishable', False) else 0.66
    if replay_open_required:
        event_record_coverage = min(event_record_coverage, 0.66)
    replay_stability_score = 1.0 if not replay_open_required else 0.66
    blockers: List[str] = []
    if event_record_coverage < 1.0:
        blockers.append('event_driven_record_incomplete')
    if replay_open_required:
        blockers.append('closeout_replay_reopened_main_wave')

    ledger = {
        'ledger_id': f"{reg['ledger_rules']['ledger_prefix']}_{stimulus_name}",
        'ledger_type': reg['ledger_rules']['active_event_type'],
        'stimulus_name': stimulus_name,
        'record_id': case_record.get('record_id'),
        'accepted_main_packet_ids': list(parallel_execution_writeback_acceptance.get('accepted_main_packet_ids', [])),
        'accepted_shadow_packet_ids': list(parallel_execution_writeback_acceptance.get('accepted_shadow_packet_ids', [])),
        'events': events,
        'event_driven_record_policy': reg['ledger_rules']['event_driven_record_policy'],
        'replay_policy': reg['ledger_rules']['closeout_replay_policy'],
    }
    ledger_state = 'event-driven-ledgered-and-replay-stable'
    if replay_open_required:
        ledger_state = 'event-driven-ledgered-but-replay-reopened'
    return {
        'version': reg['version'],
        'event_driven_replay_ledger_required': True,
        'historical_case_tracked': True,
        'ledger_state': ledger_state,
        'event_ledger': ledger,
        'event_record_coverage': round(event_record_coverage, 6),
        'replay_stability_score': round(replay_stability_score, 6),
        'closeout_replay_check_complete': True,
        'replay_open_required': replay_open_required,
        'new_coupling_evidence_count': new_coupling_evidence_count,
        'archive_watch_event_count': 0,
        'active_event_count': len(events),
        'issue_board_track': {
            'track': 'event_driven_replay_ledger_v239',
            'stimulus_name': stimulus_name,
            'ledger_state': ledger_state,
            'replay_open_required': replay_open_required,
            'new_coupling_evidence_count': new_coupling_evidence_count,
            'reason': '把正式主记录继续压成事件驱动账本，并显式检查 closeout 是否会重开已验收主波次。',
        },
        'release_blockers': blockers,
        'plain_summary': reg['simple_summary'],
    }



def build_event_driven_replay_ledger_suite(
    case_ledgers: Dict[str, Dict[str, Any]],
    governed_record_suite: Dict[str, Any],
) -> Dict[str, Any]:
    tracked_cases = {name: item for name, item in case_ledgers.items() if item.get('historical_case_tracked')}
    tracked_count = len(tracked_cases)
    event_ledgered_case_count = sum(1 for item in tracked_cases.values() if float(item.get('event_record_coverage', 0.0)) >= 1.0)
    replay_stable_case_count = sum(1 for item in tracked_cases.values() if float(item.get('replay_stability_score', 0.0)) >= 1.0)
    active_replay_checked_case_count = sum(1 for item in tracked_cases.values() if int(item.get('active_event_count', 0)) > 0)
    archive_event_case_count = sum(1 for item in tracked_cases.values() if str(item.get('ledger_state')) == 'archive-watch-event-ledgered')
    reopened_case_count = sum(1 for item in tracked_cases.values() if bool(item.get('replay_open_required', False)))
    coupling_event_case_count = sum(1 for item in tracked_cases.values() if int(item.get('new_coupling_evidence_count', 0)) > 0)
    suite_event_coverage = round(sum(float(item.get('event_record_coverage', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)
    suite_replay_stability = round(sum(float(item.get('replay_stability_score', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)
    suite_state = 'event-driven-replay-ledger-incomplete'
    if tracked_count and suite_event_coverage >= 1.0 and suite_replay_stability >= 1.0 and governed_record_suite.get('suite_record_coverage', 0.0) >= 1.0:
        suite_state = 'all-major-issues-event-ledgered-and-replay-stable'
    return {
        'tracked_case_count': tracked_count,
        'event_ledgered_case_count': event_ledgered_case_count,
        'replay_stable_case_count': replay_stable_case_count,
        'active_replay_checked_case_count': active_replay_checked_case_count,
        'archive_event_case_count': archive_event_case_count,
        'reopened_case_count': reopened_case_count,
        'coupling_event_case_count': coupling_event_case_count,
        'suite_event_coverage': suite_event_coverage,
        'suite_replay_stability': suite_replay_stability,
        'governed_record_case_count': int(governed_record_suite.get('recorded_case_count', 0)),
        'suite_state': suite_state,
        'reason': '把已验收的正式主记录继续收束成事件驱动账本，只记录关键事件，并检查 closeout 是否会重开主波次。',
    }
