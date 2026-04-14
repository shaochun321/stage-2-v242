from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_parallel_coupled_launch_registry


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def build_parallel_coupled_launch(
    stimulus_name: str,
    followup_packet_derivation: Dict[str, Any],
    bounded_execution_gate: Dict[str, Any],
    trajectory_backfill_binding: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_parallel_coupled_launch_registry()
    rules = reg['coupling_rules']
    group_rules = reg['group_rules']
    required = bool(
        stimulus_name == rules['hard_case_only_stimulus']
        and followup_packet_derivation.get('packet_derivation_required', False)
        and bounded_execution_gate.get('execution_gate_required', False)
    )

    if not required:
        return {
            'version': reg['version'],
            'parallel_coupling_required': False,
            'coupling_state': 'not-required',
            'can_launch_parallel_coupling': False,
            'serial_deep_dive_forbidden': bool(rules.get('forbid_serial_deep_dive_before_parallel_coupling', True)),
            'serial_deep_dive_exception_required': False,
            'serial_exception_reason': None,
            'coupled_launch_groups': [],
            'coupled_start_packets': [],
            'shadow_closeout_packets': [],
            'parallel_ready_axis_coverage': 0.0,
            'governed_axis_coverage': 0.0,
            'shadow_closeout_axis_coverage': 0.0,
            'information_chain_link_preserved': bool(followup_packet_derivation.get('information_chain_link_preserved', False)),
            'required_evidence': [],
            'exit_criteria': [],
            'issue_board_track': None,
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    required_axes = list(trajectory_backfill_binding.get('required_axes', []))
    all_packets = list(followup_packet_derivation.get('all_execution_packets', []))
    startable_packets = [packet for packet in all_packets if bool(packet.get('can_start'))]

    coupled_start_packets: List[Dict[str, Any]] = []
    shadow_closeout_packets: List[Dict[str, Any]] = []
    serial_exception_candidates: List[Dict[str, Any]] = []

    shadow_margin = float(rules['shadow_closeout_margin'])
    for packet in all_packets:
        if bool(packet.get('can_start')):
            coupled_start_packets.append(packet)
            continue
        state = str(packet.get('packet_state', ''))
        score_gap = float(packet.get('score_gap', 1.0))
        if state == 'evidence-closeout-before-full-start' and score_gap <= shadow_margin and bool(rules.get('allow_shadow_closeout_without_serial_exception', True)):
            shadow_packet = dict(packet)
            shadow_packet['closeout_mode'] = 'shadow-closeout'
            shadow_packet['blocks_parallel_launch'] = False
            shadow_packet['requires_serial_deep_dive'] = False
            shadow_packet['reason'] = '该轴只保留为 shadow closeout，不在并行联动前单独串行深挖。'
            shadow_closeout_packets.append(shadow_packet)
        else:
            serial_exception_candidates.append(packet)

    can_launch_parallel_coupling = bool(
        len(coupled_start_packets) >= int(rules['minimum_parallel_startable_packets'])
        and not serial_exception_candidates
    )
    serial_deep_dive_forbidden = bool(rules.get('forbid_serial_deep_dive_before_parallel_coupling', True))
    serial_deep_dive_exception_required = bool(serial_exception_candidates)

    coupled_axes = {str(packet.get('axis', '')) for packet in coupled_start_packets}
    shadow_axes = {str(packet.get('axis', '')) for packet in shadow_closeout_packets}
    governed_axes = coupled_axes | shadow_axes

    parallel_ready_axis_coverage = _clip01(len(coupled_axes) / max(len(required_axes), 1)) if required_axes else 0.0
    shadow_closeout_axis_coverage = _clip01(len(shadow_axes) / max(len(required_axes), 1)) if required_axes else 0.0
    governed_axis_coverage = _clip01(len(governed_axes) / max(len(required_axes), 1)) if required_axes else 0.0

    coupled_launch_groups: List[Dict[str, Any]] = []
    if coupled_start_packets:
        coupled_launch_groups.append({
            'group_id': f"{group_rules['coupled_group_prefix']}_main",
            'group_state': 'parallel-coupled-start',
            'launch_bundle': group_rules['parallel_bundle'],
            'packet_ids': [str(packet.get('packet_id')) for packet in coupled_start_packets],
            'axes': sorted(coupled_axes),
            'execution_object': group_rules['execution_object'],
            'execution_program': group_rules['execution_program'],
            'priority_lane': 'critical-active-coupled',
            'serial_deep_dive_forbidden': serial_deep_dive_forbidden,
            'reason': '先把已可启动 packet 组成并行联动组，避免在主联动前拆成串行深挖。',
        })
    if shadow_closeout_packets:
        coupled_launch_groups.append({
            'group_id': f"{group_rules['coupled_group_prefix']}_shadow",
            'group_state': 'shadow-closeout-followup',
            'launch_bundle': group_rules['shadow_bundle'],
            'packet_ids': [str(packet.get('packet_id')) for packet in shadow_closeout_packets],
            'axes': sorted(shadow_axes),
            'execution_object': group_rules['execution_object'],
            'execution_program': group_rules['execution_program'],
            'priority_lane': group_rules['default_priority_lane'],
            'serial_deep_dive_forbidden': serial_deep_dive_forbidden,
            'reason': '近阈值轴保留为 shadow closeout，跟随并行联动面推进，但不单独抢主线。',
        })

    coupling_state = 'parallel-coupling-blocked'
    if can_launch_parallel_coupling and shadow_closeout_packets:
        coupling_state = 'parallel-coupling-ready-with-shadow-closeout'
    elif can_launch_parallel_coupling:
        coupling_state = 'parallel-coupling-ready'

    required_evidence: List[Dict[str, Any]] = []
    exit_criteria: List[Dict[str, Any]] = []
    for packet in coupled_start_packets + shadow_closeout_packets:
        required_evidence.extend(list(packet.get('required_evidence', [])))
        exit_criteria.extend(list(packet.get('exit_criteria', [])))

    release_blockers: List[str] = []
    if shadow_closeout_packets:
        release_blockers.append('shadow_closeout_pending_before_full_clear')
    if serial_deep_dive_exception_required:
        release_blockers.append('serial_deep_dive_exception_required')

    issue_board_track = {
        'track': 'historical_parallel_coupled_launch',
        'coupled_group_count': len(coupled_launch_groups),
        'parallel_packet_ids': [str(packet.get('packet_id')) for packet in coupled_start_packets],
        'shadow_packet_ids': [str(packet.get('packet_id')) for packet in shadow_closeout_packets],
        'parallel_ready_axis_coverage': round(parallel_ready_axis_coverage, 6),
        'governed_axis_coverage': round(governed_axis_coverage, 6),
        'reason': '先做并行联动，再保留轻量 closeout；不在并行联动前重开单独串行深挖。',
    }

    return {
        'version': reg['version'],
        'parallel_coupling_required': True,
        'coupling_state': coupling_state,
        'can_launch_parallel_coupling': can_launch_parallel_coupling,
        'serial_deep_dive_forbidden': serial_deep_dive_forbidden,
        'serial_deep_dive_exception_required': serial_deep_dive_exception_required,
        'serial_exception_reason': None if not serial_deep_dive_exception_required else '存在无法纳入 shadow closeout 的未启动 packet，才允许申请串行例外。',
        'coupled_launch_groups': coupled_launch_groups,
        'coupled_start_packets': coupled_start_packets,
        'shadow_closeout_packets': shadow_closeout_packets,
        'parallel_ready_axis_coverage': round(parallel_ready_axis_coverage, 6),
        'governed_axis_coverage': round(governed_axis_coverage, 6),
        'shadow_closeout_axis_coverage': round(shadow_closeout_axis_coverage, 6),
        'information_chain_link_preserved': bool(followup_packet_derivation.get('information_chain_link_preserved', False)),
        'required_evidence': required_evidence,
        'exit_criteria': exit_criteria,
        'issue_board_track': issue_board_track,
        'release_blockers': release_blockers,
        'plain_summary': reg['simple_summary'],
    }
