from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_stage_completion_transition_guard_registry


def _archive_signoff_items(stimulus_name: str) -> List[Dict[str, Any]]:
    return [
        {
            'signoff_item_id': f'archive_signoff::{stimulus_name}',
            'item_type': 'archive_watch_signoff',
            'applies_to': stimulus_name,
            'status': 'sealed',
        }
    ]


def _active_signoff_items(accepted_main_packet_ids: List[str], accepted_shadow_packet_ids: List[str]) -> List[Dict[str, Any]]:
    items: List[Dict[str, Any]] = []
    for packet_id in accepted_main_packet_ids:
        items.append({
            'signoff_item_id': f'accepted_main_signoff::{packet_id}',
            'item_type': 'accepted_main_packet_signoff',
            'applies_to': packet_id,
            'status': 'sealed',
        })
    for packet_id in accepted_shadow_packet_ids:
        items.append({
            'signoff_item_id': f'accepted_shadow_signoff::{packet_id}',
            'item_type': 'accepted_shadow_packet_signoff',
            'applies_to': packet_id,
            'status': 'sealed',
        })
    return items


def build_stage_completion_transition_guard(
    stimulus_name: str,
    completion_handoff_operational_watch: Dict[str, Any],
    mainline_completion_robustness_validation: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_stage_completion_transition_guard_registry()
    handoff_state = str(completion_handoff_operational_watch.get('handoff_state', 'not-tracked'))
    if handoff_state == 'not-tracked':
        return {
            'version': reg['version'],
            'stage_completion_transition_guard_required': False,
            'stage_complete': False,
            'transition_guard_state': 'not-tracked',
            'stage_completion_score': 0.0,
            'transition_guard_coverage': 0.0,
            'deepening_cut_ready': False,
            'shell0_deepening_pending': False,
            'mainline_reopen_required': False,
            'signoff_items': [],
            'next_phase_recommendation': None,
            'plain_summary': reg['simple_summary'],
        }

    if handoff_state == 'archive-watch-handoff-sealed':
        return {
            'version': reg['version'],
            'stage_completion_transition_guard_required': True,
            'stage_complete': True,
            'transition_guard_state': 'archive-watch-stage-sealed',
            'stage_completion_score': 1.0,
            'transition_guard_coverage': 1.0,
            'deepening_cut_ready': False,
            'shell0_deepening_pending': False,
            'mainline_reopen_required': False,
            'signoff_items': _archive_signoff_items(stimulus_name),
            'next_phase_recommendation': {
                'phase': 'none',
                'reason': '归档 case 已封板，不应切入新的深化主线。',
            },
            'plain_summary': reg['simple_summary'],
        }

    handoff_ready = bool(completion_handoff_operational_watch.get('handoff_ready', False))
    watch_stable = bool(completion_handoff_operational_watch.get('operational_watch_stable', False))
    mainline_reopen_required = bool(completion_handoff_operational_watch.get('mainline_reopen_required', False))
    mainline_completed = bool(mainline_completion_robustness_validation.get('mainline_completed', False))
    robustness_validated = bool(mainline_completion_robustness_validation.get('robustness_validated', False))
    accepted_main_packet_ids = list(completion_handoff_operational_watch.get('accepted_main_packet_ids', []))
    accepted_shadow_packet_ids = list(completion_handoff_operational_watch.get('accepted_shadow_packet_ids', []))
    signoff_items = _active_signoff_items(accepted_main_packet_ids, accepted_shadow_packet_ids)

    stage_complete = handoff_ready and watch_stable and mainline_completed and robustness_validated and not mainline_reopen_required
    deepening_cut_ready = stage_complete
    transition_guard_state = 'stage-completion-pending'
    if stage_complete:
        transition_guard_state = 'stage-complete-shell0-deepening-guarded'

    return {
        'version': reg['version'],
        'stage_completion_transition_guard_required': True,
        'stage_complete': stage_complete,
        'transition_guard_state': transition_guard_state,
        'stage_completion_score': 1.0 if stage_complete else 0.66,
        'transition_guard_coverage': 1.0 if stage_complete and len(signoff_items) >= 3 else 0.66 if signoff_items else 0.0,
        'deepening_cut_ready': deepening_cut_ready,
        'shell0_deepening_pending': stage_complete,
        'mainline_reopen_required': mainline_reopen_required,
        'signoff_items': signoff_items,
        'accepted_main_packet_ids': accepted_main_packet_ids,
        'accepted_shadow_packet_ids': accepted_shadow_packet_ids,
        'next_phase_recommendation': {
            'phase': 'shell0-targeted-deepening',
            'reason': '当前阶段主线、鲁棒性、hand-off/watch 都已封板；下一版若继续推进，将开始切向 shell0 等深化问题。',
            'requires_user_reminder': True,
        } if stage_complete else None,
        'issue_board_track': {
            'track': 'stage_completion_transition_guard_v242',
            'stimulus_name': stimulus_name,
            'transition_guard_state': transition_guard_state,
            'reason': '把 handoff/watch 再推进成阶段完成确认和切向深化问题前的边界守卫。',
        },
        'plain_summary': reg['simple_summary'],
    }


def build_stage_completion_transition_guard_suite(
    case_guards: Dict[str, Dict[str, Any]],
    handoff_suite: Dict[str, Any],
) -> Dict[str, Any]:
    tracked_cases = {name: item for name, item in case_guards.items() if item.get('stage_completion_transition_guard_required')}
    tracked_count = len(tracked_cases)
    stage_complete_case_count = sum(1 for item in tracked_cases.values() if bool(item.get('stage_complete', False)))
    archive_stage_case_count = sum(1 for item in tracked_cases.values() if str(item.get('transition_guard_state')) == 'archive-watch-stage-sealed')
    deepening_cut_ready_case_count = sum(1 for item in tracked_cases.values() if bool(item.get('deepening_cut_ready', False)))
    reopened_case_count = sum(1 for item in tracked_cases.values() if bool(item.get('mainline_reopen_required', False)))
    suite_stage_completion_coverage = round(sum(float(item.get('stage_completion_score', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)
    suite_transition_guard_coverage = round(sum(float(item.get('transition_guard_coverage', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)

    suite_state = 'stage-completion-transition-incomplete'
    if (
        tracked_count
        and suite_stage_completion_coverage >= 1.0
        and suite_transition_guard_coverage >= 1.0
        and handoff_suite.get('suite_state') == 'all-major-issues-complete-and-handoff-watched'
    ):
        suite_state = 'current-stage-complete-shell0-deepening-next'

    return {
        'tracked_case_count': tracked_count,
        'stage_complete_case_count': stage_complete_case_count,
        'archive_stage_case_count': archive_stage_case_count,
        'deepening_cut_ready_case_count': deepening_cut_ready_case_count,
        'reopened_case_count': reopened_case_count,
        'suite_stage_completion_coverage': suite_stage_completion_coverage,
        'suite_transition_guard_coverage': suite_transition_guard_coverage,
        'suite_state': suite_state,
    }
