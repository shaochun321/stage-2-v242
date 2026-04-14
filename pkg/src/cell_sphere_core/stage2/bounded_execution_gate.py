from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_bounded_execution_gate_registry


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def _axis_scores(info_chain_alignment: Dict[str, Any]) -> Dict[str, float]:
    completeness = info_chain_alignment.get('completeness', {})
    return {
        'bottom': float(completeness.get('bottom_completeness', 1.0)),
        'process': float(completeness.get('process_completeness', 1.0)),
        'readout': float(completeness.get('readout_completeness', 1.0)),
        'protocol': float(completeness.get('protocol_completeness', 1.0)),
    }


def build_bounded_execution_gate(
    stimulus_name: str,
    family_remediation: Dict[str, Any],
    trajectory_backfill_binding: Dict[str, Any],
    trajectory_release_binding: Dict[str, Any],
    info_chain_alignment: Dict[str, Any],
    information_chain_backfill: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_bounded_execution_gate_registry()
    rules = reg['gate_rules']
    packet_rules = reg['packet_rules']
    required = bool(
        stimulus_name == rules['hard_case_only_stimulus']
        and family_remediation.get('family_remediation_required', False)
    )
    required_axes = list(trajectory_backfill_binding.get('required_axes', []))
    minimum_axis_score_for_clear = float(
        trajectory_backfill_binding.get('minimum_axis_score_for_clear', rules['default_axis_clear_floor'])
    )
    axis_scores = _axis_scores(info_chain_alignment)
    critical_tasks = list(trajectory_backfill_binding.get('critical_required_tasks', []))
    open_required_tasks = list(trajectory_backfill_binding.get('open_required_tasks', []))
    all_backfill_tasks = list(information_chain_backfill.get('tasks', []))
    task_by_axis = {str(task.get('axis', '')): task for task in (open_required_tasks or all_backfill_tasks)}
    slot_by_axis: Dict[str, List[Dict[str, Any]]] = {}
    for slot in family_remediation.get('family_task_slots', []):
        slot_by_axis.setdefault(str(slot.get('axis', '')), []).append(slot)
    critical_binding_map = {
        str(task_id): list(families)
        for task_id, families in family_remediation.get('critical_task_bindings', {}).items()
    }
    eligible_release_ceiling = str(trajectory_release_binding.get('eligible_release_ceiling', ''))

    if not required:
        return {
            'version': reg['version'],
            'execution_gate_required': False,
            'gate_state': 'not-required',
            'can_start_bounded_execution': False,
            'critical_task_execution_packets': [],
            'axis_contract_projection': [],
            'information_chain_followups': [],
            'task_bound_axis_coverage': 0.0,
            'execution_contract_axis_coverage': 0.0,
            'blocking_axes': [],
            'required_evidence': [],
            'exit_criteria': [],
            'issue_board_track': None,
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    packets: List[Dict[str, Any]] = []
    blocking_axes: List[str] = []
    required_evidence: List[Dict[str, Any]] = []
    exit_criteria: List[Dict[str, Any]] = []

    for task in critical_tasks:
        task_id = str(task.get('task_id', ''))
        axis = str(task.get('axis', ''))
        families = list(critical_binding_map.get(task_id, []))
        axis_score = round(axis_scores.get(axis, 1.0), 6)
        packet_gaps: List[str] = []
        if not families:
            packet_gaps.append('missing_family_binding')
        if axis not in task_by_axis:
            packet_gaps.append('missing_information_chain_task')
        if eligible_release_ceiling not in set(packet_rules['ready_release_tiers']):
            packet_gaps.append('release_tier_not_ready_for_bounded_execution')
        if float(family_remediation.get('family_task_coverage', 0.0)) < float(rules['minimum_family_task_coverage']):
            packet_gaps.append('family_task_coverage_incomplete')

        packet_ready = not packet_gaps
        packet_state = 'ready-for-bounded-execution' if packet_ready else 'blocked-with-contract-gaps'
        packet_required_evidence = [
            {
                'evidence_id': f'axis_score_{axis}',
                'status': 'captured',
                'axis': axis,
                'current_score': axis_score,
                'clear_floor': round(minimum_axis_score_for_clear, 6),
            },
            {
                'evidence_id': f'family_binding_{task_id}',
                'status': 'captured' if families else 'missing',
                'task_id': task_id,
                'families': families,
            },
            {
                'evidence_id': f'open_task_{task_id}',
                'status': 'captured' if axis in task_by_axis else 'missing',
                'task_id': task_id,
                'bundle': task.get('bundle'),
            },
        ]
        packet_exit_criteria = [
            {
                'criterion_id': f'exit_{task_id}_axis_clear',
                'task_id': task_id,
                'axis': axis,
                'rule': f'{axis} axis score >= {minimum_axis_score_for_clear:.2f}',
            },
            {
                'criterion_id': f'exit_{task_id}_task_closed',
                'task_id': task_id,
                'rule': f'{task_id} no longer appears in critical_required_tasks',
            },
        ]
        required_evidence.extend(packet_required_evidence)
        exit_criteria.extend(packet_exit_criteria)
        packets.append(
            {
                'packet_id': f"{packet_rules['packet_prefix']}_{task_id}",
                'task_id': task_id,
                'axis': axis,
                'supporting_families': families,
                'current_axis_score': axis_score,
                'clear_floor': round(minimum_axis_score_for_clear, 6),
                'execution_object': packet_rules['execution_object'],
                'execution_program': packet_rules['execution_program'],
                'source_bundle': task.get('bundle'),
                'priority_lane': task.get('priority_lane'),
                'must_complete_before_scale': bool(task.get('must_complete_before_scale', False)),
                'packet_state': packet_state,
                'can_start': packet_ready,
                'required_evidence': packet_required_evidence,
                'exit_criteria': packet_exit_criteria,
                'contract_gaps': packet_gaps,
                'reason': f'{task_id} 已经被 family remediation 绑定到 {", ".join(families) if families else "空 family"}，现在进一步压成 bounded execution packet。',
            }
        )
        if packet_gaps and axis not in blocking_axes:
            blocking_axes.append(axis)

    axis_contract_projection: List[Dict[str, Any]] = []
    followups: List[Dict[str, Any]] = []
    task_bound_axes = set()
    contract_bound_axes = set()
    packet_axes = {str(packet['axis']) for packet in packets}
    uncleared_axes = set(str(axis) for axis in trajectory_backfill_binding.get('uncleared_axes', []))
    axis_gap_states = reg['blocking_rules']['axis_gap_states']

    for axis in required_axes:
        explicit_task = task_by_axis.get(axis)
        slots = list(slot_by_axis.get(axis, []))
        axis_state = axis_gap_states['unbound']
        if explicit_task:
            axis_state = axis_gap_states['task_bound']
            task_bound_axes.add(axis)
            contract_bound_axes.add(axis)
        elif slots:
            axis_state = axis_gap_states['slot_bound']
            contract_bound_axes.add(axis)

        axis_entry = {
            'axis': axis,
            'axis_state': axis_state,
            'current_score': round(axis_scores.get(axis, 1.0), 6),
            'clear_floor': round(minimum_axis_score_for_clear, 6),
            'explicit_task_id': explicit_task.get('task_id') if explicit_task else None,
            'projected_slot_ids': [slot.get('slot_id') for slot in slots],
            'uncleared': axis in uncleared_axes,
        }
        axis_contract_projection.append(axis_entry)

        if axis in uncleared_axes and not explicit_task:
            followup_gaps = ['missing_explicit_information_chain_task']
            if not slots:
                followup_gaps.append('missing_family_slot_projection')
            followup_entry = {
                'axis': axis,
                'followup_state': 'needs-contract-derivation',
                'current_score': round(axis_scores.get(axis, 1.0), 6),
                'clear_floor': round(minimum_axis_score_for_clear, 6),
                'projected_slot_ids': [slot.get('slot_id') for slot in slots],
                'recommended_action': 'derive explicit bounded follow-up packet before claiming full bounded execution readiness',
                'contract_gaps': followup_gaps,
                'reason': '该轴仍属于整轨 required axes，但目前还没有独立的信息链 backfill task。',
            }
            followups.append(followup_entry)
            if axis not in blocking_axes:
                blocking_axes.append(axis)
            required_evidence.append(
                {
                    'evidence_id': f'followup_contract_{axis}',
                    'status': 'missing',
                    'axis': axis,
                    'projected_slot_ids': [slot.get('slot_id') for slot in slots],
                }
            )
            exit_criteria.append(
                {
                    'criterion_id': f'exit_{axis}_followup_bound',
                    'axis': axis,
                    'rule': f'derive explicit bounded packet for {axis} or clear {axis} score to >= {minimum_axis_score_for_clear:.2f}',
                }
            )

    task_bound_axis_coverage = _clip01(len(task_bound_axes) / max(len(required_axes), 1)) if required_axes else 0.0
    execution_contract_axis_coverage = _clip01(len(contract_bound_axes) / max(len(required_axes), 1)) if required_axes else 0.0
    any_ready_packet = any(bool(packet['can_start']) for packet in packets)

    gate_state = 'blocked-with-explicit-contract-gaps'
    if any_ready_packet and followups and bool(rules.get('allow_partial_start_when_any_critical_packet_ready', False)):
        gate_state = 'partial-start-allowed-with-followup-gaps'
    elif any_ready_packet and not followups:
        gate_state = 'ready-for-bounded-execution'

    blockers: List[str] = []
    if followups:
        blockers.extend(reg['blocking_rules']['overall_blocker_ids'])
    elif not any_ready_packet:
        blockers.append('bounded_execution_contract_gaps_open')

    issue_board_track = {
        'track': 'historical_bounded_execution_gate',
        'packet_count': len(packets),
        'followup_axes': [item['axis'] for item in followups],
        'task_bound_axis_coverage': round(task_bound_axis_coverage, 6),
        'execution_contract_axis_coverage': round(execution_contract_axis_coverage, 6),
        'reason': '把 family remediation 槽位进一步压成 execution contract，并把还只是投影的 required axes 明确留在信息链跟踪面上。',
    }

    return {
        'version': reg['version'],
        'execution_gate_required': True,
        'gate_state': gate_state,
        'can_start_bounded_execution': any_ready_packet,
        'critical_task_execution_packets': packets,
        'axis_contract_projection': axis_contract_projection,
        'information_chain_followups': followups,
        'task_bound_axis_coverage': round(task_bound_axis_coverage, 6),
        'execution_contract_axis_coverage': round(execution_contract_axis_coverage, 6),
        'blocking_axes': blocking_axes,
        'required_evidence': required_evidence,
        'exit_criteria': exit_criteria,
        'issue_board_track': issue_board_track,
        'release_blockers': sorted(set(blockers)),
        'plain_summary': reg['simple_summary'],
    }
