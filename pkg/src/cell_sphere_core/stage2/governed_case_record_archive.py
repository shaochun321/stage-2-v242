from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_governed_case_record_archive_registry


def _axis_family_projection(historical_family_binding: Dict[str, Any]) -> Dict[str, List[str]]:
    projection: Dict[str, List[str]] = {}
    for item in historical_family_binding.get('remediation_items', []):
        family = str(item.get('semantic_family'))
        for axis in item.get('related_axes', []):
            axis_name = str(axis)
            projection.setdefault(axis_name, [])
            if family not in projection[axis_name]:
                projection[axis_name].append(family)
    return projection


def _dedupe_evidence(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    seen = set()
    bundle: List[Dict[str, Any]] = []
    for record in records:
        for evidence in record.get('required_evidence', []):
            evidence_id = str(evidence.get('evidence_id'))
            if evidence_id and evidence_id not in seen:
                seen.add(evidence_id)
                bundle.append(dict(evidence))
    return bundle


def build_governed_case_record_archive(
    stimulus_name: str,
    parallel_execution_writeback_acceptance: Dict[str, Any],
    trajectory_backfill_binding: Dict[str, Any],
    historical_family_binding: Dict[str, Any],
    family_remediation: Dict[str, Any],
    followup_packet_derivation: Dict[str, Any],
    information_chain_alignment: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_governed_case_record_archive_registry()
    tracked = bool(parallel_execution_writeback_acceptance.get('historical_case_tracked', False))
    if not tracked:
        return {
            'version': reg['version'],
            'governed_case_record_archive_required': False,
            'historical_case_tracked': False,
            'record_state': 'not-tracked',
            'case_record': {},
            'governed_record_coverage': 0.0,
            'provenance_record_coverage': 0.0,
            'packet_acceptance_recorded': False,
            'family_projection_recorded': False,
            'information_chain_provenance_recorded': False,
            'case_record_publishable': False,
            'ontology_promotion_forbidden': True,
            'full_case_clear_claimable': False,
            'issue_board_track': None,
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    acceptance_state = str(parallel_execution_writeback_acceptance.get('acceptance_state', 'not-tracked'))
    archive_acceptance_states = {'archive-watch-writeback-only'}
    if acceptance_state in archive_acceptance_states:
        archive_items = list(parallel_execution_writeback_acceptance.get('issue_board_track', {}).get('archive_watch_items', []))
        return {
            'version': reg['version'],
            'governed_case_record_archive_required': True,
            'historical_case_tracked': True,
            'record_state': 'archive-watch-recorded',
            'case_record': {
                'record_id': f"{reg['record_rules']['record_prefix']}_{stimulus_name}",
                'record_type': reg['record_rules']['archive_record_type'],
                'stimulus_name': stimulus_name,
                'archive_watch_items': archive_items,
                'governance_mode': 'archive-watch-only',
            },
            'governed_record_coverage': 1.0,
            'provenance_record_coverage': 1.0,
            'packet_acceptance_recorded': True,
            'family_projection_recorded': True,
            'information_chain_provenance_recorded': True,
            'case_record_publishable': True,
            'ontology_promotion_forbidden': True,
            'full_case_clear_claimable': False,
            'issue_board_track': {
                'track': 'governed_case_record_archive_v238',
                'stimulus_name': stimulus_name,
                'record_state': 'archive-watch-recorded',
                'archive_watch_items': archive_items,
                'reason': '归档 case 保留轻量正式记录，不回拉主线，也不丢历史对齐状态。',
            },
            'release_blockers': [],
            'plain_summary': reg['simple_summary'],
        }

    axis_projection = _axis_family_projection(historical_family_binding)
    required_axes = [str(axis) for axis in trajectory_backfill_binding.get('required_axes', [])]
    required_axis_scores = {
        str(axis): float(score)
        for axis, score in trajectory_backfill_binding.get('required_axis_scores', {}).items()
    }
    family_blocks = [str(item) for item in historical_family_binding.get('highlighted_families', [])]
    packet_records: List[Dict[str, Any]] = []
    for group in parallel_execution_writeback_acceptance.get('writeback_groups', []):
        packet_records.extend(group.get('records', []))
    evidence_bundle = _dedupe_evidence(packet_records)
    provenance_axes = {
        str(axis)
        for axis in required_axes
        if axis in information_chain_alignment.get('completeness', {}) or axis in axis_projection
    }
    packet_acceptance_recorded = bool(parallel_execution_writeback_acceptance.get('accepted_main_packet_ids') or parallel_execution_writeback_acceptance.get('accepted_shadow_packet_ids'))
    family_projection_recorded = all(axis in axis_projection for axis in required_axes)
    information_chain_provenance_recorded = len(provenance_axes) == len(required_axes)
    governance_rules = reg['record_rules']

    packet_acceptance = {
        'accepted_main_packet_ids': list(parallel_execution_writeback_acceptance.get('accepted_main_packet_ids', [])),
        'accepted_shadow_packet_ids': list(parallel_execution_writeback_acceptance.get('accepted_shadow_packet_ids', [])),
        'result_writeback_coverage': float(parallel_execution_writeback_acceptance.get('result_writeback_coverage', 0.0)),
        'acceptance_coverage': float(parallel_execution_writeback_acceptance.get('acceptance_coverage', 0.0)),
    }
    evidence_path = {
        'required_axes': required_axes,
        'required_axis_scores': required_axis_scores,
        'axis_family_projection': axis_projection,
        'family_blocks': family_blocks,
        'bottom_status': float(information_chain_alignment.get('completeness', {}).get('bottom_completeness', 0.0)),
        'readout_status': float(information_chain_alignment.get('completeness', {}).get('readout_completeness', 0.0)),
        'protocol_status': float(information_chain_alignment.get('completeness', {}).get('protocol_completeness', 0.0)),
    }
    record_coverage = 1.0
    if float(parallel_execution_writeback_acceptance.get('result_writeback_coverage', 0.0)) < 1.0:
        record_coverage = min(record_coverage, float(parallel_execution_writeback_acceptance.get('result_writeback_coverage', 0.0)))
    if float(parallel_execution_writeback_acceptance.get('acceptance_coverage', 0.0)) < 1.0:
        record_coverage = min(record_coverage, float(parallel_execution_writeback_acceptance.get('acceptance_coverage', 0.0)))
    if not family_projection_recorded:
        record_coverage = min(record_coverage, 0.66)
    if not information_chain_provenance_recorded:
        record_coverage = min(record_coverage, 0.66)

    provenance_record_coverage = 1.0 if information_chain_provenance_recorded and family_projection_recorded else 0.66
    case_record_publishable = record_coverage >= 1.0 and packet_acceptance_recorded
    release_blockers: List[str] = []
    if record_coverage < 1.0:
        release_blockers.append('governed_case_record_incomplete')
    if not information_chain_provenance_recorded:
        release_blockers.append('information_chain_provenance_not_fully_recorded')
    if not family_projection_recorded:
        release_blockers.append('family_projection_not_fully_recorded')

    packet_map = {
        str(packet.get('packet_id')): packet
        for packet in followup_packet_derivation.get('all_execution_packets', [])
    }
    accepted_packets = []
    for packet_id in packet_acceptance['accepted_main_packet_ids'] + packet_acceptance['accepted_shadow_packet_ids']:
        packet = packet_map.get(packet_id, {'packet_id': packet_id})
        accepted_packets.append({
            'packet_id': packet_id,
            'axis': packet.get('axis'),
            'priority_lane': packet.get('priority_lane'),
            'source_bundle': packet.get('source_bundle'),
            'supporting_families': packet.get('supporting_families', []),
            'projected_slot_ids': packet.get('projected_slot_ids', []),
        })

    case_record = {
        'record_id': f"{governance_rules['record_prefix']}_{stimulus_name}",
        'record_type': governance_rules['governed_record_type'],
        'stimulus_name': stimulus_name,
        'governance_mode': 'accepted-parallel-execution-record',
        'required_axes': required_axes,
        'family_blocks': family_blocks,
        'packet_acceptance': packet_acceptance,
        'accepted_packets': accepted_packets,
        'evidence_path': evidence_path,
        'evidence_bundle': evidence_bundle,
        'ontology_promotion_forbidden': True,
        'family_surface_role': governance_rules['family_surface_role'],
    }

    return {
        'version': reg['version'],
        'governed_case_record_archive_required': True,
        'historical_case_tracked': True,
        'record_state': 'accepted-writeback-consolidated-into-governed-record',
        'case_record': case_record,
        'governed_record_coverage': round(record_coverage, 6),
        'provenance_record_coverage': round(provenance_record_coverage, 6),
        'packet_acceptance_recorded': packet_acceptance_recorded,
        'family_projection_recorded': family_projection_recorded,
        'information_chain_provenance_recorded': information_chain_provenance_recorded,
        'case_record_publishable': case_record_publishable,
        'ontology_promotion_forbidden': True,
        'full_case_clear_claimable': False,
        'issue_board_track': {
            'track': 'governed_case_record_archive_v238',
            'stimulus_name': stimulus_name,
            'record_state': 'accepted-writeback-consolidated-into-governed-record',
            'record_id': case_record['record_id'],
            'accepted_packet_ids': packet_acceptance['accepted_main_packet_ids'] + packet_acceptance['accepted_shadow_packet_ids'],
            'required_axes': required_axes,
            'reason': '把已验收的并行执行结果收束成正式 case 主记录：保留 family 投影、信息链证据和 packet 验收，但不升格成新 ontology。',
        },
        'release_blockers': release_blockers,
        'plain_summary': reg['simple_summary'],
    }



def build_governed_case_record_archive_suite(
    case_records: Dict[str, Dict[str, Any]],
    acceptance_suite: Dict[str, Any],
) -> Dict[str, Any]:
    tracked_cases = {name: item for name, item in case_records.items() if item.get('historical_case_tracked')}
    tracked_count = len(tracked_cases)
    recorded_case_count = sum(1 for item in tracked_cases.values() if float(item.get('governed_record_coverage', 0.0)) >= 1.0)
    active_governed_record_count = sum(1 for item in tracked_cases.values() if str(item.get('record_state')) == 'accepted-writeback-consolidated-into-governed-record')
    archive_record_count = sum(1 for item in tracked_cases.values() if str(item.get('record_state')) == 'archive-watch-recorded')
    publishable_case_record_count = sum(1 for item in tracked_cases.values() if bool(item.get('case_record_publishable', False)))
    ontology_promotion_forbidden_case_count = sum(1 for item in tracked_cases.values() if bool(item.get('ontology_promotion_forbidden', False)))
    suite_record_coverage = round(sum(float(item.get('governed_record_coverage', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)
    suite_provenance_coverage = round(sum(float(item.get('provenance_record_coverage', 0.0)) for item in tracked_cases.values()) / max(tracked_count, 1), 6)

    suite_state = 'governed-case-record-archive-incomplete'
    if (
        tracked_count
        and suite_record_coverage >= 1.0
        and suite_provenance_coverage >= 1.0
        and acceptance_suite.get('suite_acceptance_coverage', 0.0) >= 1.0
    ):
        suite_state = 'all-major-issues-consolidated-into-governed-case-records'

    return {
        'tracked_case_count': tracked_count,
        'recorded_case_count': recorded_case_count,
        'active_governed_record_count': active_governed_record_count,
        'archive_record_count': archive_record_count,
        'publishable_case_record_count': publishable_case_record_count,
        'ontology_promotion_forbidden_case_count': ontology_promotion_forbidden_case_count,
        'suite_record_coverage': suite_record_coverage,
        'suite_provenance_coverage': suite_provenance_coverage,
        'accepted_case_count': int(acceptance_suite.get('accepted_case_count', 0)),
        'suite_state': suite_state,
        'reason': '把已验收的并行执行结果继续收束成正式 case 主记录，保留 family 投影和链路证据，但不把 family surface 升成新本体。',
    }
