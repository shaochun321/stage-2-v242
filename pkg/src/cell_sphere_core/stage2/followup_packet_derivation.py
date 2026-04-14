from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_followup_packet_derivation_registry


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def build_followup_packet_derivation(
    stimulus_name: str,
    bounded_execution_gate: Dict[str, Any],
    family_remediation: Dict[str, Any],
    trajectory_backfill_binding: Dict[str, Any],
    info_chain_alignment: Dict[str, Any],
    information_chain_backfill: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_followup_packet_derivation_registry()
    rules = reg['derivation_rules']
    packet_rules = reg['packet_rules']
    required = bool(
        stimulus_name == rules['hard_case_only_stimulus']
        and bounded_execution_gate.get('execution_gate_required', False)
    )

    if not required:
        return {
            'version': reg['version'],
            'packet_derivation_required': False,
            'packet_board_state': 'not-required',
            'derived_followup_packets': [],
            'all_execution_packets': list(bounded_execution_gate.get('critical_task_execution_packets', [])),
            'packetized_followup_axes': [],
            'startable_followup_axes': [],
            'evidence_closeout_axes': [],
            'unresolved_axes': [],
            'packetized_axis_coverage': 0.0,
            'startable_axis_coverage': 0.0,
            'information_chain_link_preserved': False,
            'required_evidence': [],
            'exit_criteria': [],
            'issue_board_track': None,
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    all_backfill_tasks = list(information_chain_backfill.get('tasks', []))
    task_by_axis = {str(task.get('axis', '')): task for task in all_backfill_tasks}
    axis_scores = {
        'bottom': float(info_chain_alignment.get('completeness', {}).get('bottom_completeness', 1.0)),
        'process': float(info_chain_alignment.get('completeness', {}).get('process_completeness', 1.0)),
        'readout': float(info_chain_alignment.get('completeness', {}).get('readout_completeness', 1.0)),
        'protocol': float(info_chain_alignment.get('completeness', {}).get('protocol_completeness', 1.0)),
    }
    clear_floor = float(trajectory_backfill_binding.get('minimum_axis_score_for_clear', rules['default_axis_clear_floor']))
    required_axes = list(trajectory_backfill_binding.get('required_axes', []))
    followups = list(bounded_execution_gate.get('information_chain_followups', []))
    near_clear_margin = float(rules['near_clear_margin'])

    derived_followup_packets: List[Dict[str, Any]] = []
    packetized_followup_axes: List[str] = []
    startable_followup_axes: List[str] = []
    evidence_closeout_axes: List[str] = []
    unresolved_axes: List[str] = []
    required_evidence: List[Dict[str, Any]] = []
    exit_criteria: List[Dict[str, Any]] = []

    for item in followups:
        axis = str(item.get('axis', ''))
        projected_slot_ids = list(item.get('projected_slot_ids', []))
        source_task = task_by_axis.get(axis)
        axis_score = round(axis_scores.get(axis, 1.0), 6)
        score_gap = round(max(0.0, clear_floor - axis_score), 6)
        has_slots = bool(projected_slot_ids)
        has_explicit_task = source_task is not None
        can_start = False
        packet_state = 'blocked-awaiting-derivation-inputs'
        derivation_mode = 'axis-followup-derivation'
        contract_gaps: List[str] = []

        if has_explicit_task:
            can_start = True
            packet_state = 'ready-from-information-chain-task'
            derivation_mode = 'promote-existing-information-chain-task'
        elif has_slots:
            can_start = True
            packet_state = 'ready-from-family-projected-slot'
            derivation_mode = 'derive-from-family-slot'
        elif score_gap <= near_clear_margin:
            can_start = False
            packet_state = 'evidence-closeout-before-full-start'
            derivation_mode = 'derive-near-clear-evidence-closeout'
            evidence_closeout_axes.append(axis)
        else:
            can_start = False
            packet_state = 'blocked-awaiting-slot-or-task'
            derivation_mode = 'derive-but-hold'
            contract_gaps.append('missing_followup_start_surface')

        packetized_followup_axes.append(axis)
        if can_start:
            startable_followup_axes.append(axis)
        if not can_start:
            unresolved_axes.append(axis)

        packet_required_evidence = [
            {
                'evidence_id': f'followup_axis_score_{axis}',
                'status': 'captured',
                'axis': axis,
                'current_score': axis_score,
                'clear_floor': round(clear_floor, 6),
                'score_gap': score_gap,
            },
            {
                'evidence_id': f'followup_slots_{axis}',
                'status': 'captured' if has_slots else 'not-applicable',
                'axis': axis,
                'projected_slot_ids': projected_slot_ids,
            },
            {
                'evidence_id': f'followup_task_{axis}',
                'status': 'captured' if has_explicit_task else 'derived',
                'axis': axis,
                'task_id': source_task.get('task_id') if source_task else None,
            },
        ]
        packet_exit_criteria = [
            {
                'criterion_id': f'exit_followup_{axis}_clear',
                'axis': axis,
                'rule': f'{axis} axis score >= {clear_floor:.2f}',
            },
            {
                'criterion_id': f'exit_followup_{axis}_explicit_packet_closed',
                'axis': axis,
                'rule': f'close derived followup packet for {axis} with explicit evidence trail',
            },
        ]
        required_evidence.extend(packet_required_evidence)
        exit_criteria.extend(packet_exit_criteria)
        derived_followup_packets.append(
            {
                'packet_id': f"{packet_rules['packet_prefix']}_{axis}",
                'axis': axis,
                'derived_task_id': source_task.get('task_id') if source_task else f"D_{axis}",
                'packet_state': packet_state,
                'can_start': can_start,
                'derivation_mode': derivation_mode,
                'projected_slot_ids': projected_slot_ids,
                'source_task_id': source_task.get('task_id') if source_task else None,
                'source_bundle': source_task.get('bundle') if source_task else packet_rules['default_followup_bundle'],
                'execution_object': packet_rules['execution_object'],
                'execution_program': packet_rules['execution_program'],
                'priority_lane': packet_rules['priority_by_axis'].get(axis, packet_rules['default_priority_lane']),
                'must_complete_before_scale': axis in set(packet_rules['must_complete_axes']),
                'current_axis_score': axis_score,
                'clear_floor': round(clear_floor, 6),
                'score_gap': score_gap,
                'required_evidence': packet_required_evidence,
                'exit_criteria': packet_exit_criteria,
                'contract_gaps': contract_gaps,
                'information_chain_source': {
                    'followup_state': item.get('followup_state'),
                    'recommended_action': item.get('recommended_action'),
                    'original_contract_gaps': list(item.get('contract_gaps', [])),
                },
                'reason': '把 bounded execution gate 里仍是 follow-up 的轴压成显式 packet，同时保留它来自信息链缺口而不是新主线的事实。',
            }
        )

    critical_packets = list(bounded_execution_gate.get('critical_task_execution_packets', []))
    all_packets = critical_packets + derived_followup_packets
    packetized_axis_coverage = _clip01(len(set(packetized_followup_axes) | {str(packet.get('axis', '')) for packet in critical_packets}) / max(len(required_axes), 1)) if required_axes else 0.0
    startable_axes = set(startable_followup_axes) | {str(packet.get('axis', '')) for packet in critical_packets if packet.get('can_start')}
    startable_axis_coverage = _clip01(len(startable_axes) / max(len(required_axes), 1)) if required_axes else 0.0

    packet_board_state = 'packet-board-incomplete'
    if packetized_axis_coverage >= 1.0 and unresolved_axes:
        packet_board_state = 'full-axis-packetized-with-light-closeout'
    elif packetized_axis_coverage >= 1.0:
        packet_board_state = 'fully-packetized-and-startable'

    issue_board_track = {
        'track': 'historical_followup_packet_derivation',
        'packet_count': len(all_packets),
        'derived_followup_count': len(derived_followup_packets),
        'packetized_followup_axes': packetized_followup_axes,
        'unresolved_axes': unresolved_axes,
        'reason': '把 execution gate 中仍未成包的 follow-up 轴补成显式 packet，但保留它们的信息链来源和证据路径。',
    }

    blockers: List[str] = []
    if packetized_axis_coverage < 1.0:
        blockers.append('followup_axis_packetization_incomplete')
    if unresolved_axes:
        blockers.append('light_closeout_followups_pending')

    return {
        'version': reg['version'],
        'packet_derivation_required': True,
        'packet_board_state': packet_board_state,
        'derived_followup_packets': derived_followup_packets,
        'all_execution_packets': all_packets,
        'packetized_followup_axes': packetized_followup_axes,
        'startable_followup_axes': startable_followup_axes,
        'evidence_closeout_axes': evidence_closeout_axes,
        'unresolved_axes': unresolved_axes,
        'packetized_axis_coverage': round(packetized_axis_coverage, 6),
        'startable_axis_coverage': round(startable_axis_coverage, 6),
        'information_chain_link_preserved': True,
        'required_evidence': required_evidence,
        'exit_criteria': exit_criteria,
        'issue_board_track': issue_board_track,
        'release_blockers': blockers,
        'plain_summary': reg['simple_summary'],
    }
