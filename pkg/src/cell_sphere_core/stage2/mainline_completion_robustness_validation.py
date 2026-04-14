from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_mainline_completion_robustness_validation_registry


def _archive_guardrails(stimulus_name: str, archive_watch_items: List[str]) -> List[Dict[str, Any]]:
    return [
        {
            'modification_id': f'archive_watch_guard::{stimulus_name}',
            'modification_type': 'archive_watch_guardrail',
            'applies_to': stimulus_name,
            'status': 'accepted',
            'payload': {'archive_watch_items': archive_watch_items},
        }
    ]


def _active_guardrails(
    governed_case_record_archive: Dict[str, Any],
    parallel_execution_writeback_acceptance: Dict[str, Any],
) -> List[Dict[str, Any]]:
    guardrails: List[Dict[str, Any]] = []
    accepted_main_packet_ids = list(parallel_execution_writeback_acceptance.get('accepted_main_packet_ids', []))
    for packet_id in accepted_main_packet_ids:
        guardrails.append({
            'modification_id': f'guardrail::{packet_id}',
            'modification_type': 'accepted_packet_guardrail',
            'applies_to': packet_id,
            'status': 'applied-without-reopen',
            'payload': {
                'packet_id': packet_id,
                'record_id': governed_case_record_archive.get('case_record', {}).get('record_id'),
            },
        })
    for packet_id in list(parallel_execution_writeback_acceptance.get('accepted_shadow_packet_ids', [])):
        guardrails.append({
            'modification_id': f'shadow_guard::{packet_id}',
            'modification_type': 'shadow_closeout_guardrail',
            'applies_to': packet_id,
            'status': 'applied-without-reopen',
            'payload': {
                'packet_id': packet_id,
                'closeout_complete': bool(parallel_execution_writeback_acceptance.get('protocol_shadow_closeout_complete', False)),
            },
        })
    return guardrails


def build_mainline_completion_robustness_validation(
    stimulus_name: str,
    governed_case_record_archive: Dict[str, Any],
    event_driven_replay_ledger: Dict[str, Any],
    parallel_execution_writeback_acceptance: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_mainline_completion_robustness_validation_registry()
    tracked = bool(governed_case_record_archive.get('historical_case_tracked', False))
    if not tracked:
        return {
            'version': reg['version'],
            'mainline_completion_robustness_validation_required': False,
            'historical_case_tracked': False,
            'validation_state': 'not-tracked',
            'mainline_completion_score': 0.0,
            'robustness_validation_coverage': 0.0,
            'modification_patch_coverage': 0.0,
            'mainline_reopen_required': False,
            'guardrail_modifications': [],
            'mainline_completed': False,
            'robustness_validated': False,
            'modification_patch_count': 0,
            'archive_guardrail_count': 0,
            'active_guardrail_count': 0,
            'issue_board_track': None,
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    record_state = str(governed_case_record_archive.get('record_state', 'not-tracked'))
    replay_stable = float(event_driven_replay_ledger.get('replay_stability_score', 0.0)) >= 1.0 and not bool(event_driven_replay_ledger.get('replay_open_required', False))
    publishable = bool(governed_case_record_archive.get('case_record_publishable', False)) or record_state == 'archive-watch-recorded'

    if record_state == 'archive-watch-recorded':
        archive_watch_items = list(governed_case_record_archive.get('case_record', {}).get('archive_watch_items', []))
        guardrails = _archive_guardrails(stimulus_name, archive_watch_items)
        return {
            'version': reg['version'],
            'mainline_completion_robustness_validation_required': True,
            'historical_case_tracked': True,
            'validation_state': 'archive-watch-mainline-guarded',
            'mainline_completion_score': 1.0,
            'robustness_validation_coverage': 1.0,
            'modification_patch_coverage': 1.0,
            'mainline_reopen_required': False,
            'guardrail_modifications': guardrails,
            'mainline_completed': True,
            'robustness_validated': True,
            'modification_patch_count': len(guardrails),
            'archive_guardrail_count': len(guardrails),
            'active_guardrail_count': 0,
            'issue_board_track': {
                'track': 'mainline_completion_robustness_validation_v240',
                'stimulus_name': stimulus_name,
                'validation_state': 'archive-watch-mainline-guarded',
                'reason': '归档 case 保留在主线完成与鲁棒性验证面里，但只附加 archive-watch guardrail，不回流到 active mainline。',
            },
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    accepted_main_packet_ids = list(parallel_execution_writeback_acceptance.get('accepted_main_packet_ids', []))
    accepted_shadow_packet_ids = list(parallel_execution_writeback_acceptance.get('accepted_shadow_packet_ids', []))
    accepted_main_ok = len(accepted_main_packet_ids) >= 2
    shadow_ok = bool(parallel_execution_writeback_acceptance.get('protocol_shadow_closeout_complete', False))
    writeback_ok = float(parallel_execution_writeback_acceptance.get('acceptance_coverage', 0.0)) >= 1.0
    new_coupling = int(event_driven_replay_ledger.get('new_coupling_evidence_count', 0))
    mainline_completed = publishable and replay_stable and writeback_ok and accepted_main_ok
    robustness_validated = mainline_completed and shadow_ok and new_coupling == 0
    guardrails = _active_guardrails(governed_case_record_archive, parallel_execution_writeback_acceptance)
    modification_patch_coverage = 1.0 if robustness_validated and len(guardrails) >= 3 else 0.66 if guardrails else 0.0
    blockers: List[str] = []
    if not mainline_completed:
        blockers.append('mainline_completion_unproven')
    if not robustness_validated:
        blockers.append('robustness_validation_incomplete')
    if modification_patch_coverage < 1.0:
        blockers.append('guardrail_modification_incomplete')
    validation_state = 'mainline-completion-pending'
    if mainline_completed and robustness_validated and modification_patch_coverage >= 1.0:
        validation_state = 'mainline-complete-and-robustness-validated'
    elif mainline_completed:
        validation_state = 'mainline-complete-but-robustness-pending'

    return {
        'version': reg['version'],
        'mainline_completion_robustness_validation_required': True,
        'historical_case_tracked': True,
        'validation_state': validation_state,
        'mainline_completion_score': 1.0 if mainline_completed else 0.66,
        'robustness_validation_coverage': 1.0 if robustness_validated else 0.66,
        'modification_patch_coverage': round(modification_patch_coverage, 6),
        'mainline_reopen_required': False,
        'guardrail_modifications': guardrails,
        'mainline_completed': mainline_completed,
        'robustness_validated': robustness_validated,
        'modification_patch_count': len(guardrails),
        'archive_guardrail_count': 0,
        'active_guardrail_count': len(guardrails),
        'accepted_main_packet_ids': accepted_main_packet_ids,
        'accepted_shadow_packet_ids': accepted_shadow_packet_ids,
        'issue_board_track': {
            'track': 'mainline_completion_robustness_validation_v240',
            'stimulus_name': stimulus_name,
            'validation_state': validation_state,
            'accepted_main_packet_ids': accepted_main_packet_ids,
            'accepted_shadow_packet_ids': accepted_shadow_packet_ids,
            'reason': '把主线推进到完成判定层，并在不重开主线的前提下补入鲁棒性验证与 guardrail 修改。',
        },
        'release_blockers': blockers,
        'plain_summary': reg['simple_summary'],
    }



def build_mainline_completion_robustness_validation_suite(
    case_validations: Dict[str, Dict[str, Any]],
    ledger_suite: Dict[str, Any],
) -> Dict[str, Any]:
    tracked_cases = {name: item for name, item in case_validations.items() if item.get('historical_case_tracked')}
    tracked_count = len(tracked_cases)
    completed_case_count = sum(1 for item in tracked_cases.values() if bool(item.get('mainline_completed', False)))
    robustness_validated_case_count = sum(1 for item in tracked_cases.values() if bool(item.get('robustness_validated', False)))
    active_guardrail_case_count = sum(1 for item in tracked_cases.values() if int(item.get('active_guardrail_count', 0)) > 0)
    archive_guardrail_case_count = sum(1 for item in tracked_cases.values() if int(item.get('archive_guardrail_count', 0)) > 0)
    reopened_case_count = sum(1 for item in tracked_cases.values() if bool(item.get('mainline_reopen_required', False)))
    suite_completion_coverage = round(sum(float(item.get('mainline_completion_score', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)
    suite_robustness_coverage = round(sum(float(item.get('robustness_validation_coverage', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)
    suite_modification_coverage = round(sum(float(item.get('modification_patch_coverage', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)

    suite_state = 'mainline-completion-or-robustness-incomplete'
    if tracked_count and suite_completion_coverage >= 1.0 and suite_robustness_coverage >= 1.0 and suite_modification_coverage >= 1.0 and ledger_suite.get('suite_replay_stability', 0.0) >= 1.0:
        suite_state = 'all-major-issues-mainline-complete-and-robustness-validated'

    return {
        'tracked_case_count': tracked_count,
        'completed_case_count': completed_case_count,
        'robustness_validated_case_count': robustness_validated_case_count,
        'active_guardrail_case_count': active_guardrail_case_count,
        'archive_guardrail_case_count': archive_guardrail_case_count,
        'reopened_case_count': reopened_case_count,
        'suite_completion_coverage': suite_completion_coverage,
        'suite_robustness_coverage': suite_robustness_coverage,
        'suite_modification_coverage': suite_modification_coverage,
        'event_ledgered_case_count': int(ledger_suite.get('event_ledgered_case_count', 0)),
        'suite_state': suite_state,
        'reason': '主线在事件驱动账本保持稳定的前提下进入完成判定层，并并行补入鲁棒性验证和不重开主线的 guardrail 修改。',
    }
