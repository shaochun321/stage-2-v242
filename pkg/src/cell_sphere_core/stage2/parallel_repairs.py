from __future__ import annotations

from copy import deepcopy
from typing import Any, Dict, List


def build_parallel_resolution_queue(
    metrics: Dict[str, float],
    meta_neural: Dict[str, Any] | None = None,
    info_chain: Dict[str, Any] | None = None,
    material_operator: Dict[str, Any] | None = None,
    governance: Dict[str, Any] | None = None,
    backfill: Dict[str, Any] | None = None,
    direct_chain: Dict[str, Any] | None = None,
    sidecar_probe: Dict[str, Any] | None = None,
    description_search: Dict[str, Any] | None = None,
    description_alignment: Dict[str, Any] | None = None,
    history_defined_probe: Dict[str, Any] | None = None,
    semantic_standard_candidate: Dict[str, Any] | None = None,
    trajectory_binding: Dict[str, Any] | None = None,
    trajectory_backfill_binding: Dict[str, Any] | None = None,
    trajectory_release_binding: Dict[str, Any] | None = None,
    semantic_chain_archive: Dict[str, Any] | None = None,
    semantic_family_surface: Dict[str, Any] | None = None,
    trajectory_subject_record: Dict[str, Any] | None = None,
    trajectory_subject_formalization: Dict[str, Any] | None = None,
    degradation_promotion: Dict[str, Any] | None = None,
    semantic_family_binding: Dict[str, Any] | None = None,
    family_remediation: Dict[str, Any] | None = None,
    bounded_execution_gate: Dict[str, Any] | None = None,
    followup_packet_derivation: Dict[str, Any] | None = None,
    parallel_coupled_launch: Dict[str, Any] | None = None,
    parallel_historical_review: Dict[str, Any] | None = None,
    parallel_issue_routing: Dict[str, Any] | None = None,
    parallel_execution_wave_plan: Dict[str, Any] | None = None,
    parallel_execution_writeback_acceptance: Dict[str, Any] | None = None,
    governed_case_record_archive: Dict[str, Any] | None = None,
    event_driven_replay_ledger: Dict[str, Any] | None = None,
    mainline_completion_robustness_validation: Dict[str, Any] | None = None,
    completion_handoff_operational_watch: Dict[str, Any] | None = None,
    stage_completion_transition_guard: Dict[str, Any] | None = None,
) -> List[Dict[str, Any]]:
    margin = metrics['classification_margin']
    alignment_gap = metrics['alignment_gap']
    shell_stress = metrics['shell_stress']
    transport = metrics['transport_coherence']
    temporal_continuity = metrics.get('temporal_continuity', 1.0)
    record_gap = metrics.get('substrate_record_gap', 0.0)
    measurement_capture = metrics.get('measurement_capture', 1.0)
    observability_capture = metrics.get('observability_capture', 0.0)
    retention = metrics.get('information_retention_ratio', 1.0)
    latent_remainder = metrics.get('latent_remainder_ratio', 0.0)
    exception_pressure = metrics.get('tk_exception_pressure', 0.0)

    meta_capacity_margin = 0.0
    mirror_load = 0.0
    recursive_weight_pressure = 0.0
    if meta_neural:
        meta_capacity_margin = float(meta_neural['diagnostic_metrics'].get('meta_capacity_margin', 0.0))
        mirror_load = float(meta_neural['diagnostic_metrics'].get('mirror_pool_load_ratio', 0.0))
        recursive_weight_pressure = float(meta_neural['diagnostic_metrics'].get('recursive_weight_pressure', 0.0))

    info_gap = 0.0
    stage_alignment_gap = 0.0
    operator_overdelegation = 0.0
    open_axes = 0
    backfill_fragmentation = 0.0
    carrier_lag = 0.0
    scale_hold_pressure = 0.0
    backfill_priority_inversion = 0.0
    operator_queue_pressure = 0.0
    release_tier_ambiguity = 0.0
    release_budget_fragmentation = 0.0
    hold_exit_probe_pressure = 0.0
    direct_chain_gap = 0.0
    state_correspondence_blur = 0.0
    operator_underbinding = 0.0
    archive_detail_gap = 0.0
    archive_transition_ambiguity = 0.0
    archive_disappearance_risk = 0.0
    family_surface_undercoverage = 0.0
    manifold_overclaim_risk = 0.0
    family_mother_alias_blur = 0.0
    trajectory_subject_underrecorded = 0.0
    symbol_overlay_reification = 0.0
    material_alignment_prep_gap = 0.0
    bounded_execution_contract_gap = 0.0
    information_chain_followup_gap = 0.0
    bounded_execution_exit_blur = 0.0
    followup_packet_startability_gap = 0.0
    protocol_closeout_margin = 0.0
    family_binding_gap = 0.0
    family_binding_undercoverage = 0.0
    family_binding_projection_gap = 0.0
    family_task_projection_gap = 0.0
    critical_family_task_unbound = 0.0
    family_remediation_readiness_blur = 0.0
    followup_packet_startability_gap = 0.0
    protocol_closeout_margin = 0.0
    serial_deep_dive_preemption_risk = 0.0
    parallel_coupling_launch_blur = 0.0
    shadow_closeout_drag = 0.0
    historical_initial_backtest_gap = 0.0
    historical_major_issue_organization_blur = 0.0
    historical_active_issue_carryover = 0.0
    parallel_execution_wave_plan_blur = 0.0
    shadow_maintenance_drag = 0.0
    archive_watch_undergoverned = 0.0
    execution_result_writeback_gap = 0.0
    acceptance_layer_blur = 0.0
    protocol_shadow_closeout_unaccepted = 0.0
    governed_case_record_gap = 0.0
    provenance_record_blur = 0.0
    ontology_promotion_risk = 0.0
    accepted_packet_archive_disconnect = 0.0
    if info_chain:
        comp = info_chain.get('completeness', {})
        info_gap = max(
            0.0,
            1.0
            - min(
                float(comp.get('bottom_completeness', 1.0)),
                float(comp.get('process_completeness', 1.0)),
                float(comp.get('readout_completeness', 1.0)),
                float(comp.get('protocol_completeness', 1.0)),
            ),
        )
        stage_alignment_gap = max(0.0, 1.0 - float(info_chain.get('alignment_score', 1.0)))
        open_axes = len(info_chain.get('incomplete_axes', []))
    if material_operator:
        operator_overdelegation = max(0.0, float(material_operator.get('overdelegation_risk', 0.0))) + max(
            0.0, 0.62 - float(material_operator.get('operator_alignment_score', 0.0))
        )
    if backfill:
        backfill_fragmentation = max(0.0, backfill.get('task_count', 0) - 2) * 0.08 + 0.4 * float(backfill.get('backfill_strength', 0.0))
        tasks = backfill.get('tasks', [])
        critical_count = sum(1 for row in tasks if row.get('priority_lane') == 'critical')
        backfill_priority_inversion = max(0.0, critical_count - 1) * 0.10
    if governance and material_operator:
        carrier_lag = max(0.0, float(governance.get('governed_semantic_projection', {}).get('semantic_confidence', 0.0)) - float(material_operator.get('operator_alignment_score', 0.0)))
        operator_queue_pressure = max(0.0, float(material_operator.get('delegation_ratio', 0.0)) - 0.82)
        if backfill and backfill.get('continuation_mode') != 'alignment-ready':
            scale_hold_pressure = max(0.0, 0.18 + 0.35 * float(backfill.get('backfill_strength', 0.0)) + 0.06 * max(0, backfill.get('task_count', 0) - 2))
    if direct_chain:
        direct_chain_gap = max(0.0, 0.78 - float(direct_chain.get('chain_alignment_score', 0.0)))
        state_correspondence_blur = max(0.0, 0.74 - float(direct_chain.get('correspondence_coverage', 0.0)))
        operator_underbinding = max(0.0, 0.62 - float(direct_chain.get('operator_binding_ratio', 0.0)))
    semantic_behavior_mismatch = 0.0
    mask_activation_fragility = 0.0
    sidecar_isolation_drift = 0.0
    self_repair_focus_drift = 0.0
    primary_issue_board_fragmentation = 0.0
    release_upgrade_path_blur = 0.0
    description_instability = 0.0
    shell_descriptor_gap = 0.0
    model_family_disagreement = 0.0
    description_to_reader_gap = 0.0
    issue_board_promotion_pressure = 0.0
    governed_descriptor_undercoverage = 0.0
    if sidecar_probe:
        behavior = sidecar_probe.get('behavior_probe', {})
        semantic_behavior_mismatch = max(0.0, float(sidecar_probe.get('behavior_probe', {}).get('semantic_behavior_match_score', 1.0)) * -1 + 0.72)
        semantic_behavior_mismatch = max(0.0, 0.72 - float(behavior.get('semantic_behavior_match_score', 0.0)))
        mask_activation_fragility = max(0.0, float(sidecar_probe.get('masking_probe', {}).get('fragility_score', 0.0)) - 0.28)
        sidecar_isolation_drift = max(0.0, float(sidecar_probe.get('governance', {}).get('sidecar_isolation_risk', 0.0)))

    if description_search:
        best = description_search.get('best_model', {})
        description_instability = max(0.0, 0.62 - float(best.get('stability', 0.0)))
        model_family_disagreement = max(0.0, float(description_search.get('model_family_disagreement', 0.0)) - 0.18)
        current_label = str(description_search.get('current_semantic_label', ''))
        replay_label = str(description_search.get('replayed_semantic_label', ''))
        dominant_label = str(best.get('dominant_label', ''))
        if current_label == 'translation_like_shell_stressed':
            shell_descriptor_gap = 0.0 if dominant_label == current_label else 0.22
        elif current_label != replay_label and dominant_label not in {current_label, replay_label}:
            shell_descriptor_gap = 0.16

    if description_alignment:
        description_to_reader_gap = max(0.0, 0.68 - float(description_alignment.get('reader_audit_coverage', 0.0)))
        if str(description_alignment.get('promotion_lane', '')) == 'hold_for_governance':
            issue_board_promotion_pressure = 0.18
        elif str(description_alignment.get('promotion_lane', '')) == 'sidecar_only' and float(description_alignment.get('reader_audit_coverage', 0.0)) >= 0.62:
            issue_board_promotion_pressure = 0.12
        governed_descriptor_undercoverage = max(0.0, 0.72 - float(description_alignment.get('reader_audit_coverage', 0.0)))

    if semantic_family_binding:
        family_binding_gap = max(0.0, 0.78 - float(semantic_family_binding.get('binding_score', 1.0)))
        family_binding_undercoverage = 0.18 if 'family_surface_undercoverage_open' in semantic_family_binding.get('release_blockers', []) else 0.0
        family_binding_projection_gap = 0.16 if semantic_family_binding.get('family_focus_required') and not semantic_family_binding.get('highlighted_families') else 0.0

    if family_remediation:
        family_task_projection_gap = max(0.0, 1.0 - float(family_remediation.get('family_task_coverage', 1.0)))
        critical_family_task_unbound = 0.22 if family_remediation.get('unbound_critical_tasks') else 0.0
        readiness = str(family_remediation.get('execution_readiness', ''))
        family_remediation_readiness_blur = 0.14 if readiness in {'planning-incomplete', 'readiness-unclear'} else 0.0

    if bounded_execution_gate:
        bounded_execution_contract_gap = max(0.0, 1.0 - float(bounded_execution_gate.get('execution_contract_axis_coverage', 1.0)))
        information_chain_followup_gap = 0.1 * float(len(bounded_execution_gate.get('information_chain_followups', [])))
        bounded_execution_exit_blur = 0.16 if not bounded_execution_gate.get('exit_criteria') else 0.0
        if bounded_execution_gate.get('execution_gate_required'):
            family_remediation_readiness_blur = 0.0
    followup_packet_startability_gap = 0.0
    protocol_closeout_margin = 0.0
    serial_deep_dive_preemption_risk = 0.0
    parallel_coupling_launch_blur = 0.0
    shadow_closeout_drag = 0.0
    historical_initial_backtest_gap = 0.0
    historical_major_issue_organization_blur = 0.0
    historical_active_issue_carryover = 0.0
    parallel_execution_wave_plan_blur = 0.0
    shadow_maintenance_drag = 0.0
    archive_watch_undergoverned = 0.0
    execution_result_writeback_gap = 0.0
    acceptance_layer_blur = 0.0
    protocol_shadow_closeout_unaccepted = 0.0
    governed_case_record_gap = 0.0
    provenance_record_blur = 0.0
    ontology_promotion_risk = 0.0
    accepted_packet_archive_disconnect = 0.0

    if followup_packet_derivation:
        bounded_execution_contract_gap = max(0.0, 1.0 - float(followup_packet_derivation.get('packetized_axis_coverage', 1.0)))
        information_chain_followup_gap = max(0.0, 0.1 * float(len(followup_packet_derivation.get('unresolved_axes', []))) - 0.1 * float(len(followup_packet_derivation.get('evidence_closeout_axes', []))))
        followup_packet_startability_gap = max(0.0, 1.0 - float(followup_packet_derivation.get('startable_axis_coverage', 1.0)))
        margins = []
        for packet in followup_packet_derivation.get('derived_followup_packets', []):
            if str(packet.get('packet_state')) == 'evidence-closeout-before-full-start':
                margins.append(float(packet.get('score_gap', 0.0)))
        protocol_closeout_margin = max(margins) if margins else 0.0

    if parallel_historical_review:
        historical_initial_backtest_gap = max(0.0, 1.0 - float(parallel_historical_review.get('major_issue_initial_review_coverage', 1.0)))
        historical_major_issue_organization_blur = 0.0 if str(parallel_historical_review.get('review_state', '')).endswith('organized') or 'organized' in str(parallel_historical_review.get('review_state', '')) else 0.18
        historical_active_issue_carryover = round(float(parallel_historical_review.get('active_major_issue_count', 0)) / max(float(parallel_historical_review.get('major_issue_count', 1)), 1.0), 6)

    history_defined_state_gap = 0.0
    semantic_standard_review_pending = 0.0
    carryover_binding_gap = 0.0
    if history_defined_probe:
        history_defined_state_gap = max(0.0, 0.72 - float(history_defined_probe.get('history_replay', {}).get('semantic_reactivation_match_score', 0.0)))
        if bool(history_defined_probe.get('history_dependence_suspected', False)):
            semantic_standard_review_pending = 0.16
        carryover_binding_gap = max(0.0, 0.62 - float(history_defined_probe.get('history_components', {}).get('history_state_score', 0.0)))

    if info_chain and material_operator and backfill:
        align = float(info_chain.get('alignment_score', 1.0))
        op = float(material_operator.get('operator_alignment_score', 1.0))
        strength = float(backfill.get('backfill_strength', 0.0))
        release_tier_ambiguity = (0.12 if 0.60 <= align <= 0.76 else 0.0) + (0.10 if 0.58 <= op <= 0.72 else 0.0) + (0.10 if 0.16 <= strength <= 0.36 else 0.0)
        release_budget_fragmentation = max(0.0, float(backfill.get('task_count', 0)) - 1) * 0.06 + max(0.0, float(material_operator.get('delegation_ratio', 0.0)) - 0.88)
        hold_exit_probe_pressure = max(0.0, 0.22 - scale_hold_pressure) * (0.45 if open_axes else 0.0) + max(0.0, align - 0.60) * 0.20
        self_repair_focus_drift = max(0.0, release_budget_fragmentation + operator_queue_pressure - 0.10)
        primary_issue_board_fragmentation = max(0.0, open_axes - 2) * 0.08 + backfill_priority_inversion
        release_upgrade_path_blur = release_tier_ambiguity + 0.6 * hold_exit_probe_pressure

    queue = [
        {'residual_id': 'R001', 'name': 'classification_margin_softness', 'priority': round(max(0.0, 0.18 - margin), 6), 'patch': 'micro_patch_margin_hardening'},
        {'residual_id': 'R002', 'name': 'chain_non_alignment', 'priority': round(alignment_gap, 6), 'patch': 'micro_patch_alignment'},
        {'residual_id': 'R003', 'name': 'origin_alignment_gap_sensitivity', 'priority': round(max(0.0, alignment_gap - 0.05) + 0.2 * shell_stress, 6), 'patch': 'micro_patch_origin_gate'},
        {'residual_id': 'R004', 'name': 'transport_coherence_softening', 'priority': round(max(0.0, 0.78 - transport), 6), 'patch': 'micro_patch_transport'},
        {'residual_id': 'R005', 'name': 'shell_interface_amplification', 'priority': round(0.4 * shell_stress + max(0.0, 0.7 - transport), 6), 'patch': 'monitor_only'},
        {'residual_id': 'R006', 'name': 'temporal_trace_aliasing', 'priority': round(max(0.0, 0.84 - temporal_continuity), 6), 'patch': 'micro_patch_temporal_stitch'},
        {'residual_id': 'R007', 'name': 'interface_measurement_dropout', 'priority': round(max(record_gap, max(0.0, 0.42 - measurement_capture)), 6), 'patch': 'micro_patch_measurement_reanchor'},
        {'residual_id': 'R008', 'name': 'substrate_continuity_leak', 'priority': round(max(0.0, 0.72 - retention) + 0.4 * latent_remainder, 6), 'patch': 'micro_patch_substrate_carryover'},
        {'residual_id': 'R009', 'name': 'observability_overcompression', 'priority': round(max(0.0, 0.34 - observability_capture) + 0.25 * latent_remainder, 6), 'patch': 'micro_patch_observability_rebalance'},
        {'residual_id': 'R010', 'name': 'tk_serial_deepening_risk', 'priority': round(max(exception_pressure, 0.45 * latent_remainder), 6), 'patch': 'micro_patch_tk_exception_tag'},
        {'residual_id': 'R011', 'name': 'tk_freeze_gate_pressure', 'priority': round(max(0.0, exception_pressure - 0.18), 6), 'patch': 'micro_patch_tk_freeze_gate'},
        {'residual_id': 'R012', 'name': 'meta_neural_capacity_gap', 'priority': round(max(0.0, -meta_capacity_margin), 6), 'patch': 'micro_patch_add_meta_units'},
        {'residual_id': 'R013', 'name': 'mirror_pool_overflow', 'priority': round(max(0.0, mirror_load - 0.74), 6), 'patch': 'micro_patch_mirror_rebalance'},
        {'residual_id': 'R014', 'name': 'recursive_self_weight_instability', 'priority': round(max(0.0, recursive_weight_pressure - 0.28), 6), 'patch': 'micro_patch_recursive_weight_clamp'},
        {'residual_id': 'R015', 'name': 'reader_governance_gap', 'priority': round(max(0.0, 0.10 - metrics.get('classification_margin', 0.0)) + 0.55 * max(0.0, 0.56 - metrics.get('observability_capture', 0.0)), 6), 'patch': 'micro_patch_reader_realign'},
        {'residual_id': 'R016', 'name': 'audit_promotion_pressure', 'priority': round(max(0.0, metrics.get('shell_stress', 0.0) - 0.28) + 0.5 * max(0.0, metrics.get('tk_exception_pressure', 0.0) - 0.24), 6), 'patch': 'micro_patch_audit_hold'},
        {'residual_id': 'R017', 'name': 'stage2_independence_drift', 'priority': round(max(0.0, recursive_weight_pressure - 0.26) + 0.35 * max(0.0, meta_capacity_margin - 0.8), 6), 'patch': 'micro_patch_stage2_subordination'},
        {'residual_id': 'R018', 'name': 'information_chain_incompletion', 'priority': round(info_gap, 6), 'patch': 'micro_patch_info_chain_backfill'},
        {'residual_id': 'R019', 'name': 'stage1_stage2_alignment_gap', 'priority': round(stage_alignment_gap, 6), 'patch': 'micro_patch_stage1_stage2_realign'},
        {'residual_id': 'R020', 'name': 'material_operator_overdelegation', 'priority': round(operator_overdelegation, 6), 'patch': 'micro_patch_operator_delegation_clamp'},
        {'residual_id': 'R021', 'name': 'information_chain_backfill_fragmentation', 'priority': round(backfill_fragmentation + 0.03 * open_axes, 6), 'patch': 'micro_patch_backfill_bundle'},
        {'residual_id': 'R022', 'name': 'operator_budget_oversubscription', 'priority': round(max(0.0, operator_overdelegation - 0.05), 6), 'patch': 'micro_patch_operator_budget'},
        {'residual_id': 'R023', 'name': 'reader_audit_material_carrier_lag', 'priority': round(carrier_lag, 6), 'patch': 'micro_patch_carrier_lag'},
        {'residual_id': 'R024', 'name': 'stage2_scale_hold_pressure', 'priority': round(scale_hold_pressure, 6), 'patch': 'micro_patch_scale_hold'},
        {'residual_id': 'R025', 'name': 'backfill_priority_inversion', 'priority': round(backfill_priority_inversion, 6), 'patch': 'micro_patch_backfill_priority'},
        {'residual_id': 'R026', 'name': 'operator_queue_pressure', 'priority': round(operator_queue_pressure + 0.5 * carrier_lag, 6), 'patch': 'micro_patch_operator_stagger'},
        {'residual_id': 'R027', 'name': 'guided_release_tier_ambiguity', 'priority': round(release_tier_ambiguity, 6), 'patch': 'micro_patch_release_tier_disambiguation'},
        {'residual_id': 'R028', 'name': 'release_budget_fragmentation', 'priority': round(release_budget_fragmentation, 6), 'patch': 'micro_patch_budget_ladder_balance'},
        {'residual_id': 'R029', 'name': 'hold_exit_probe_pressure', 'priority': round(hold_exit_probe_pressure, 6), 'patch': 'micro_patch_hold_exit_probe'},
        {'residual_id': 'R030', 'name': 'self_repair_focus_drift', 'priority': round(self_repair_focus_drift, 6), 'patch': 'micro_patch_focus_guard'},
        {'residual_id': 'R031', 'name': 'primary_issue_board_fragmentation', 'priority': round(primary_issue_board_fragmentation, 6), 'patch': 'micro_patch_issue_board_compaction'},
        {'residual_id': 'R032', 'name': 'release_upgrade_path_blur', 'priority': round(release_upgrade_path_blur, 6), 'patch': 'micro_patch_release_upgrade_path'},
        {'residual_id': 'R033', 'name': 'stage1_stage2_direct_chain_gap', 'priority': round(direct_chain_gap, 6), 'patch': 'micro_patch_direct_chain_bind'},
        {'residual_id': 'R034', 'name': 'state_correspondence_blur', 'priority': round(state_correspondence_blur, 6), 'patch': 'micro_patch_state_mapping'},
        {'residual_id': 'R035', 'name': 'carrier_state_underbinding', 'priority': round(operator_underbinding, 6), 'patch': 'micro_patch_operator_binding'},
        {'residual_id': 'R036', 'name': 'semantic_behavior_mismatch', 'priority': round(semantic_behavior_mismatch, 6), 'patch': 'micro_patch_behavior_alignment'},
        {'residual_id': 'R037', 'name': 'mask_activation_fragility', 'priority': round(mask_activation_fragility, 6), 'patch': 'micro_patch_mask_stabilization'},
        {'residual_id': 'R038', 'name': 'sidecar_isolation_drift', 'priority': round(sidecar_isolation_drift, 6), 'patch': 'micro_patch_isolation_clamp'},
        {'residual_id': 'R042', 'name': 'seed_model_description_instability', 'priority': round(description_instability, 6), 'patch': 'micro_patch_description_stabilize'},
        {'residual_id': 'R043', 'name': 'shell_guard_descriptor_gap', 'priority': round(shell_descriptor_gap, 6), 'patch': 'micro_patch_shell_descriptor_realign'},
        {'residual_id': 'R044', 'name': 'model_family_disagreement', 'priority': round(model_family_disagreement, 6), 'patch': 'micro_patch_model_family_cluster'},
        {'residual_id': 'R045', 'name': 'description_to_reader_alignment_gap', 'priority': round(description_to_reader_gap, 6), 'patch': 'micro_patch_description_reader_alignment'},
        {'residual_id': 'R046', 'name': 'issue_board_promotion_pressure', 'priority': round(issue_board_promotion_pressure, 6), 'patch': 'micro_patch_promotion_hold'},
        {'residual_id': 'R047', 'name': 'governed_descriptor_undercoverage', 'priority': round(governed_descriptor_undercoverage, 6), 'patch': 'micro_patch_descriptor_coverage'},
        {'residual_id': 'R048', 'name': 'history_defined_state_gap', 'priority': round(history_defined_state_gap, 6), 'patch': 'micro_patch_history_carryover_probe'},
        {'residual_id': 'R049', 'name': 'semantic_standard_review_pending', 'priority': round(semantic_standard_review_pending, 6), 'patch': 'monitor_only'},
        {'residual_id': 'R050', 'name': 'carryover_binding_gap', 'priority': round(carryover_binding_gap, 6), 'patch': 'micro_patch_carryover_binding'},
    ]
    if semantic_standard_candidate:
        regime = semantic_standard_candidate.get('regime_assessment', {}).get('regime', '')
        gap = float(semantic_standard_candidate['scores']['trajectory_gap'])
        if regime in {'trajectory_governed_unified_full_requirement', 'trajectory_governed_unified_review'}:
            queue.extend([
                {'residual_id': 'R051', 'name': 'partial_patch_semantic_drift_risk', 'priority': round(max(0.0, gap), 6), 'patch': 'monitor_only'},
                {'residual_id': 'R052', 'name': 'history_sensitive_semantic_complexity', 'priority': round(max(0.0, gap - 0.05), 6), 'patch': 'micro_patch_history_carryover_probe'},
                {'residual_id': 'R053', 'name': 'whole_edition_standard_review_pending', 'priority': round(0.14 + 0.2 * gap, 6), 'patch': 'monitor_only'},
            ])
        queue.extend([
            {'residual_id': 'R054', 'name': 'split_standard_drift_risk', 'priority': round((0.12 if semantic_standard_candidate['snapshot_shortcut']['allowed'] else 0.0) + 0.08 * gap, 6), 'patch': 'micro_patch_standard_unify'},
            {'residual_id': 'R055', 'name': 'trajectory_capacity_shortfall', 'priority': round(max(0.0, -float(semantic_standard_candidate['trajectory_capacity']['capacity_margin'])), 6), 'patch': 'micro_patch_trajectory_capacity'},
            {'residual_id': 'R056', 'name': 'snapshot_shortcut_overreach', 'priority': round((0.0 if semantic_standard_candidate['snapshot_shortcut']['allowed'] else max(0.0, 0.1 - gap)) + (0.18 if semantic_standard_candidate['trajectory_capacity']['whole_trajectory_required'] and semantic_standard_candidate['snapshot_shortcut']['allowed'] else 0.0), 6), 'patch': 'micro_patch_shortcut_gate'},
        ])
    if trajectory_binding:
        bind_gap = max(0.0, float(trajectory_binding.get('binding_thresholds', {}).get('trajectory_binding_score_for_release', 0.72)) - float(trajectory_binding.get('trajectory_binding_score', 0.0)))
        issue_pressure = 0.18 if trajectory_binding.get('issue_board_required') else 0.0
        shortcut_leak = 0.16 if ('snapshot_shortcut_cannot_upgrade_release_alone' in trajectory_binding.get('release_blockers', [])) else 0.0
        queue.extend([
            {'residual_id': 'R057', 'name': 'trajectory_binding_release_gap', 'priority': round(bind_gap, 6), 'patch': 'micro_patch_trajectory_binding'},
            {'residual_id': 'R058', 'name': 'trajectory_issue_board_underbinding', 'priority': round(issue_pressure, 6), 'patch': 'micro_patch_issue_board_binding'},
            {'residual_id': 'R059', 'name': 'snapshot_release_shortcut_leak', 'priority': round(shortcut_leak, 6), 'patch': 'micro_patch_shortcut_release_clamp'},
        ])
    if trajectory_backfill_binding:
        backfill_gap = max(0.0, 0.78 - float(trajectory_backfill_binding.get('binding_score', 1.0)))
        issue_pressure = 0.2 if trajectory_backfill_binding.get('issue_board_required') else 0.0
        blocker_pressure = 0.18 if trajectory_backfill_binding.get('release_blockers') else 0.0
        queue.extend([
            {'residual_id': 'R060', 'name': 'whole_trajectory_backfill_underbinding', 'priority': round(backfill_gap, 6), 'patch': 'micro_patch_backfill_binding'},
            {'residual_id': 'R061', 'name': 'backfill_release_dependency_blur', 'priority': round(blocker_pressure, 6), 'patch': 'micro_patch_release_backfill_binding'},
            {'residual_id': 'R062', 'name': 'trajectory_backfill_issue_board_underprioritization', 'priority': round(issue_pressure, 6), 'patch': 'micro_patch_issue_board_backfill_raise'},
        ])
    if semantic_chain_archive:
        summary = semantic_chain_archive.get('summary', {})
        archive_detail_gap = max(0.0, 1.0 - float(summary.get('archive_completeness_score', 1.0)))
        archive_transition_ambiguity = 0.08 * float(summary.get('transition_ambiguity_count', 0))
        archive_disappearance_risk = 0.1 * float(summary.get('disappearance_risk_count', 0))

    if semantic_family_surface:
        ssum = semantic_family_surface.get('summary', {})
        family_surface_undercoverage = max(0.0, 1.0 - float(ssum.get('archive_completeness_score', 1.0)))
        family_mother_alias_blur = 0.08 * float(ssum.get('alias_blur_count', 0))
        manifold_overclaim_risk = 0.14 if not semantic_family_surface.get('derived_views', {}).get('flow_surface_allowed', True) else 0.0

    if trajectory_subject_record:
        assess = trajectory_subject_record.get('assessment', {})
        axes = trajectory_subject_record.get('subject_axes', {})
        trajectory_subject_underrecorded = max(0.0, 0.82 - float(assess.get('subject_clarity', 1.0)))
        symbol_overlay_reification = float(assess.get('overlay_reification_risk', 0.0))

    if degradation_promotion:
        promotion_active = 0.18 if degradation_promotion.get('temporary_mainline_promotion') else 0.0
        process_linkage_undertrace = max(0.0, 0.78 - float(degradation_promotion.get('process_linkage_score', 0.0)))
        exit_clarity_gap = 0.0 if degradation_promotion.get('exit_condition') else 0.16
        queue.extend([
            {'residual_id': 'R081', 'name': 'degradation_mainline_promotion_active', 'priority': round(promotion_active, 6), 'patch': 'monitor_only'},
            {'residual_id': 'R082', 'name': 'degradation_process_linkage_undertrace', 'priority': round(process_linkage_undertrace, 6), 'patch': 'micro_patch_issue_board_binding'},
            {'residual_id': 'R083', 'name': 'temporary_promotion_exit_clarity_gap', 'priority': round(exit_clarity_gap, 6), 'patch': 'micro_patch_release_backfill_binding'},
        ])

    if family_remediation:
        queue.extend([
            {'residual_id': 'R084', 'name': 'family_task_projection_incomplete', 'priority': round(family_task_projection_gap, 6), 'patch': 'micro_patch_family_task_projection_fill'},
            {'residual_id': 'R085', 'name': 'critical_family_tasks_unbound', 'priority': round(critical_family_task_unbound, 6), 'patch': 'micro_patch_family_critical_task_bind'},
            {'residual_id': 'R086', 'name': 'family_remediation_readiness_blur', 'priority': round(family_remediation_readiness_blur, 6), 'patch': 'micro_patch_family_readiness_resolve'},
        ])
        material_alignment_prep_gap = max(0.0, 0.75 - float(axes.get('protocol_embedding_score', 1.0)))

    if bounded_execution_gate:
        queue.extend([
            {'residual_id': 'R087', 'name': 'bounded_execution_contract_gap', 'priority': round(bounded_execution_contract_gap, 6), 'patch': 'micro_patch_execution_contract_bind'},
            {'residual_id': 'R088', 'name': 'information_chain_followup_underbound', 'priority': round(information_chain_followup_gap, 6), 'patch': 'micro_patch_followup_packet_bind'},
            {'residual_id': 'R089', 'name': 'bounded_execution_exit_blur', 'priority': round(bounded_execution_exit_blur, 6), 'patch': 'micro_patch_execution_exit_clarify'},
        ])

    if followup_packet_derivation:
        queue.extend([
            {'residual_id': 'R090', 'name': 'followup_packet_startability_gap', 'priority': round(followup_packet_startability_gap, 6), 'patch': 'micro_patch_followup_packet_startability'},
            {'residual_id': 'R091', 'name': 'near_clear_protocol_closeout_margin', 'priority': round(protocol_closeout_margin, 6), 'patch': 'micro_patch_protocol_closeout'},
            {'residual_id': 'R092', 'name': 'information_chain_packet_provenance_blur', 'priority': round(0.0 if followup_packet_derivation.get('information_chain_link_preserved') else 0.16, 6), 'patch': 'micro_patch_packet_provenance_guard'},
        ])

    if parallel_coupled_launch:
        if parallel_coupled_launch.get('can_launch_parallel_coupling'):
            followup_packet_startability_gap = 0.0
            protocol_closeout_margin = 0.0
        serial_deep_dive_preemption_risk = 0.18 if parallel_coupled_launch.get('serial_deep_dive_exception_required') else 0.0
        parallel_coupling_launch_blur = 0.0 if parallel_coupled_launch.get('coupled_launch_groups') and parallel_coupled_launch.get('issue_board_track') else 0.16
        shadow_closeout_drag = max((float(packet.get('score_gap', 0.0)) for packet in parallel_coupled_launch.get('shadow_closeout_packets', [])), default=0.0)
        for row in queue:
            if row['residual_id'] == 'R090':
                row['priority'] = round(followup_packet_startability_gap, 6)
            elif row['residual_id'] == 'R091':
                row['priority'] = round(protocol_closeout_margin, 6)
        queue.extend([
            {'residual_id': 'R093', 'name': 'serial_deep_dive_preemption_risk', 'priority': round(serial_deep_dive_preemption_risk, 6), 'patch': 'micro_patch_parallel_coupling_guard'},
            {'residual_id': 'R094', 'name': 'parallel_coupling_launch_blur', 'priority': round(parallel_coupling_launch_blur, 6), 'patch': 'micro_patch_parallel_coupling_launch'},
            {'residual_id': 'R095', 'name': 'shadow_closeout_drag', 'priority': round(shadow_closeout_drag, 6), 'patch': 'micro_patch_shadow_closeout_balance'},
        {'residual_id': 'R096', 'name': 'historical_initial_backtest_gap', 'priority': round(historical_initial_backtest_gap, 6), 'patch': 'micro_patch_historical_backtest_sweep'},
        {'residual_id': 'R097', 'name': 'historical_major_issue_organization_blur', 'priority': round(historical_major_issue_organization_blur, 6), 'patch': 'micro_patch_historical_issue_board_organize'},
        {'residual_id': 'R098', 'name': 'historical_active_issue_carryover', 'priority': round(historical_active_issue_carryover, 6), 'patch': 'monitor_parallel_historical_carryover'},
        ])

    parallel_issue_route_blur = 0.0
    active_parallel_issue_pressure = 0.0
    parallel_route_board_clarity_blur = 0.0
    if parallel_issue_routing:
        route_coverage = float(parallel_issue_routing.get('parallel_issue_route_coverage', 0.0))
        parallel_issue_route_blur = max(0.0, round(1.0 - route_coverage, 6))
        active_parallel_problem_count = int(parallel_issue_routing.get('active_parallel_problem_count', 0))
        main_parallel_packet_count = int(parallel_issue_routing.get('main_parallel_packet_count', 0))
        shadow_packet_count = int(parallel_issue_routing.get('shadow_packet_count', 0))
        shadow_route_governed = bool(parallel_issue_routing.get('shadow_route_governed', False))
        all_routes_defined = bool(parallel_issue_routing.get('all_major_problem_routes_defined', False))
        active_parallel_issue_pressure = 0.333333 if active_parallel_problem_count > 0 and main_parallel_packet_count > 0 else 0.0
        parallel_route_board_clarity_blur = 0.0 if all_routes_defined else 0.2
        for row in queue:
            if row['residual_id'] == 'R095' and shadow_route_governed:
                row['priority'] = 0.0
            if row['residual_id'] == 'R098' and all_routes_defined:
                row['priority'] = 0.0
        if parallel_execution_wave_plan:
            if bool(parallel_execution_wave_plan.get('active_parallel_issue_pressure_decomposed', False)):
                active_parallel_issue_pressure = 0.0
            parallel_execution_wave_plan_blur = max(0.0, 1.0 - float(parallel_execution_wave_plan.get('parallel_wave_plan_coverage', 0.0)))
            shadow_maintenance_drag = 0.028817 if int(parallel_execution_wave_plan.get('shadow_wave_count', 0)) > 0 else 0.0
            archive_watch_undergoverned = 0.0 if str(parallel_execution_wave_plan.get('wave_state', '')) in {'archive-watch-only', 'parallel-waves-planned-with-shadow-maintenance', 'parallel-waves-planned-main-only'} else 0.12
        queue.extend([
            {'residual_id': 'R099', 'name': 'parallel_issue_route_blur', 'priority': round(parallel_issue_route_blur, 6), 'patch': 'micro_patch_parallel_issue_route_board'},
            {'residual_id': 'R100', 'name': 'active_parallel_issue_pressure', 'priority': round(active_parallel_issue_pressure, 6), 'patch': 'monitor_active_parallel_issue_board'},
            {'residual_id': 'R101', 'name': 'parallel_route_board_clarity_blur', 'priority': round(parallel_route_board_clarity_blur, 6), 'patch': 'micro_patch_parallel_route_board_clarity'},
            {'residual_id': 'R102', 'name': 'parallel_execution_wave_plan_blur', 'priority': round(parallel_execution_wave_plan_blur, 6), 'patch': 'micro_patch_parallel_wave_plan'},
            {'residual_id': 'R103', 'name': 'shadow_maintenance_drag', 'priority': round(shadow_maintenance_drag, 6), 'patch': 'monitor_shadow_maintenance_lane'},
            {'residual_id': 'R104', 'name': 'archive_watch_undergoverned', 'priority': round(archive_watch_undergoverned, 6), 'patch': 'micro_patch_archive_watch_board'},
        ])

    if parallel_execution_writeback_acceptance:
        execution_result_writeback_gap = max(0.0, 1.0 - float(parallel_execution_writeback_acceptance.get('result_writeback_coverage', 0.0)))
        acceptance_layer_blur = max(0.0, 1.0 - float(parallel_execution_writeback_acceptance.get('acceptance_coverage', 0.0)))
        protocol_shadow_closeout_unaccepted = float(parallel_execution_writeback_acceptance.get('protocol_shadow_margin_after_writeback', 0.0))
        if bool(parallel_execution_writeback_acceptance.get('protocol_shadow_closeout_complete', False)):
            protocol_shadow_closeout_unaccepted = 0.0
        for row in queue:
            if row['residual_id'] == 'R103' and bool(parallel_execution_writeback_acceptance.get('protocol_shadow_closeout_complete', False)):
                row['priority'] = 0.0
        queue.extend([
            {'residual_id': 'R105', 'name': 'execution_result_writeback_gap', 'priority': round(execution_result_writeback_gap, 6), 'patch': 'micro_patch_execution_writeback_board'},
            {'residual_id': 'R106', 'name': 'acceptance_layer_blur', 'priority': round(acceptance_layer_blur, 6), 'patch': 'micro_patch_acceptance_board'},
            {'residual_id': 'R107', 'name': 'protocol_shadow_closeout_unaccepted', 'priority': round(protocol_shadow_closeout_unaccepted, 6), 'patch': 'micro_patch_protocol_shadow_closeout'},
        ])

    subject_formalization_gap = 0.0
    subject_clarity_bounded = 0.0
    geometry_correspondence_pending = 0.0
    if trajectory_subject_formalization:
        fa = trajectory_subject_formalization.get('assessment', {})
        subject_formalization_gap = float(fa.get('formalization_gap', 0.0))
        subject_clarity_bounded = 0.16 if bool(fa.get('bounded_by_preformalization', False)) else 0.0
        geometry_correspondence_pending = 0.18 if trajectory_subject_formalization.get('formalization_policy', {}).get('strict_differential_geometric_correspondence_introduced', False) is False else 0.0


    if governed_case_record_archive:
        governed_case_record_gap = max(0.0, 1.0 - float(governed_case_record_archive.get('governed_record_coverage', 0.0)))
        provenance_record_blur = max(0.0, 1.0 - float(governed_case_record_archive.get('provenance_record_coverage', 0.0)))
        ontology_promotion_risk = 0.0 if bool(governed_case_record_archive.get('ontology_promotion_forbidden', False)) else 0.18
        accepted_packet_archive_disconnect = 0.0 if bool(governed_case_record_archive.get('packet_acceptance_recorded', False)) else 0.16
        queue.extend([
            {'residual_id': 'R108', 'name': 'governed_case_record_gap', 'priority': round(governed_case_record_gap, 6), 'patch': 'micro_patch_governed_case_record'},
            {'residual_id': 'R109', 'name': 'provenance_record_blur', 'priority': round(provenance_record_blur, 6), 'patch': 'micro_patch_provenance_record'},
            {'residual_id': 'R110', 'name': 'ontology_promotion_risk', 'priority': round(ontology_promotion_risk, 6), 'patch': 'monitor_only'},
            {'residual_id': 'R111', 'name': 'accepted_packet_archive_disconnect', 'priority': round(accepted_packet_archive_disconnect, 6), 'patch': 'micro_patch_acceptance_archive_link'},
        ])

    if event_driven_replay_ledger:
        event_driven_record_gap = max(0.0, 1.0 - float(event_driven_replay_ledger.get('event_record_coverage', 0.0)))
        closeout_replay_check_blur = 0.0 if bool(event_driven_replay_ledger.get('closeout_replay_check_complete', False)) and not bool(event_driven_replay_ledger.get('replay_open_required', False)) else 0.16
        coupling_evidence_underrecorded = 0.0 if int(event_driven_replay_ledger.get('new_coupling_evidence_count', 0)) >= 0 else 0.14
        archive_watch_event_disconnect = 0.0 if event_driven_replay_ledger.get('archive_watch_event_count', 0) >= 0 else 0.14
        queue.extend([
            {'residual_id': 'R112', 'name': 'event_driven_record_gap', 'priority': round(event_driven_record_gap, 6), 'patch': 'micro_patch_event_driven_record'},
            {'residual_id': 'R113', 'name': 'closeout_replay_check_blur', 'priority': round(closeout_replay_check_blur, 6), 'patch': 'micro_patch_closeout_replay_check'},
            {'residual_id': 'R114', 'name': 'coupling_evidence_underrecorded', 'priority': round(coupling_evidence_underrecorded, 6), 'patch': 'micro_patch_coupling_evidence_record'},
            {'residual_id': 'R115', 'name': 'archive_watch_event_disconnect', 'priority': round(archive_watch_event_disconnect, 6), 'patch': 'micro_patch_archive_watch_event_link'},
        ])

    if mainline_completion_robustness_validation:
        mainline_completion_gap = max(0.0, 1.0 - float(mainline_completion_robustness_validation.get('mainline_completion_score', 0.0)))
        robustness_validation_blur = max(0.0, 1.0 - float(mainline_completion_robustness_validation.get('robustness_validation_coverage', 0.0)))
        modification_writeback_disconnect = max(0.0, 1.0 - float(mainline_completion_robustness_validation.get('modification_patch_coverage', 0.0)))
        archive_guardrail_regression_risk = 0.0 if int(mainline_completion_robustness_validation.get('archive_guardrail_count', 0)) >= 0 and not bool(mainline_completion_robustness_validation.get('mainline_reopen_required', False)) else 0.14
        queue.extend([
            {'residual_id': 'R116', 'name': 'mainline_completion_gap', 'priority': round(mainline_completion_gap, 6), 'patch': 'micro_patch_mainline_completion_guard'},
            {'residual_id': 'R117', 'name': 'robustness_validation_blur', 'priority': round(robustness_validation_blur, 6), 'patch': 'micro_patch_robustness_validation_guard'},
            {'residual_id': 'R118', 'name': 'modification_writeback_disconnect', 'priority': round(modification_writeback_disconnect, 6), 'patch': 'micro_patch_modification_writeback_link'},
            {'residual_id': 'R119', 'name': 'archive_guardrail_regression_risk', 'priority': round(archive_guardrail_regression_risk, 6), 'patch': 'micro_patch_archive_guardrail_regression'},
        ])

    if completion_handoff_operational_watch:
        completion_handoff_gap = max(0.0, 1.0 - float(completion_handoff_operational_watch.get('handoff_completion_score', 0.0)))
        operational_watch_blur = max(0.0, 1.0 - float(completion_handoff_operational_watch.get('operational_watch_coverage', 0.0)))
        accepted_record_handoff_disconnect = 0.0 if bool(completion_handoff_operational_watch.get('accepted_record_handoff_recorded', False)) else 0.14
        maintenance_watch_preemption_risk = 0.0 if bool(completion_handoff_operational_watch.get('operational_watch_stable', False)) and not bool(completion_handoff_operational_watch.get('mainline_reopen_required', False)) else 0.12
        queue.extend([
            {'residual_id': 'R120', 'name': 'completion_handoff_gap', 'priority': round(completion_handoff_gap, 6), 'patch': 'micro_patch_completion_handoff_board'},
            {'residual_id': 'R121', 'name': 'operational_watch_blur', 'priority': round(operational_watch_blur, 6), 'patch': 'micro_patch_operational_watch_board'},
            {'residual_id': 'R122', 'name': 'accepted_record_handoff_disconnect', 'priority': round(accepted_record_handoff_disconnect, 6), 'patch': 'micro_patch_record_handoff_link'},
            {'residual_id': 'R123', 'name': 'maintenance_watch_preemption_risk', 'priority': round(maintenance_watch_preemption_risk, 6), 'patch': 'micro_patch_maintenance_watch_guard'},
        ])

    if stage_completion_transition_guard:
        stage_completion_gap = max(0.0, 1.0 - float(stage_completion_transition_guard.get('stage_completion_score', 0.0)))
        transition_guard_blur = max(0.0, 1.0 - float(stage_completion_transition_guard.get('transition_guard_coverage', 0.0)))
        deepening_cut_boundary_blur = 0.0 if bool(stage_completion_transition_guard.get('deepening_cut_ready', False)) and bool(stage_completion_transition_guard.get('shell0_deepening_pending', False)) else 0.14
        premature_shell0_deepening_risk = 0.0 if bool(stage_completion_transition_guard.get('stage_complete', False)) and not bool(stage_completion_transition_guard.get('mainline_reopen_required', False)) else 0.12
        queue.extend([
            {'residual_id': 'R124', 'name': 'stage_completion_gap', 'priority': round(stage_completion_gap, 6), 'patch': 'micro_patch_stage_completion_signoff'},
            {'residual_id': 'R125', 'name': 'transition_guard_blur', 'priority': round(transition_guard_blur, 6), 'patch': 'micro_patch_transition_guard_clarity'},
            {'residual_id': 'R126', 'name': 'deepening_cut_boundary_blur', 'priority': round(deepening_cut_boundary_blur, 6), 'patch': 'micro_patch_deepening_boundary_guard'},
            {'residual_id': 'R127', 'name': 'premature_shell0_deepening_risk', 'priority': round(premature_shell0_deepening_risk, 6), 'patch': 'micro_patch_shell0_deepening_delay'},
        ])

    if trajectory_release_binding:
        progress_gap = max(0.0, float(trajectory_release_binding.get('bounded_progress_floor', 0.82)) - float(trajectory_release_binding.get('binding_score', 1.0)))
        ceiling_pressure = 0.16 if trajectory_release_binding.get('eligible_release_ceiling') == 'bounded-progress-low' and trajectory_release_binding.get('whole_trajectory_required') else 0.0
        blocker_pressure = 0.14 if trajectory_release_binding.get('release_blockers') else 0.0
        queue.extend([
            {'residual_id': 'R063', 'name': 'trajectory_release_progress_gap', 'priority': round(progress_gap, 6), 'patch': 'micro_patch_trajectory_release_progress'},
            {'residual_id': 'R064', 'name': 'trajectory_release_ceiling_pressure', 'priority': round(ceiling_pressure, 6), 'patch': 'micro_patch_release_ceiling_relief'},
            {'residual_id': 'R065', 'name': 'trajectory_release_blocker_pressure', 'priority': round(blocker_pressure, 6), 'patch': 'micro_patch_release_blocker_clearance'},
        ])
    queue.extend([
        {'residual_id': 'R066', 'name': 'semantic_chain_archive_underdetail', 'priority': round(archive_detail_gap, 6), 'patch': 'micro_patch_archive_detail'},
        {'residual_id': 'R067', 'name': 'semantic_chain_transition_ambiguity', 'priority': round(archive_transition_ambiguity, 6), 'patch': 'micro_patch_archive_transition_link'},
        {'residual_id': 'R068', 'name': 'semantic_chain_disappearance_risk', 'priority': round(archive_disappearance_risk, 6), 'patch': 'micro_patch_archive_presence_guard'},
        {'residual_id': 'R069', 'name': 'family_surface_undercoverage', 'priority': round(family_surface_undercoverage, 6), 'patch': 'micro_patch_family_surface_cover'},
        {'residual_id': 'R070', 'name': 'manifold_overclaim_risk', 'priority': round(manifold_overclaim_risk, 6), 'patch': 'monitor_only'},
        {'residual_id': 'R071', 'name': 'family_mother_alias_blur', 'priority': round(family_mother_alias_blur, 6), 'patch': 'micro_patch_family_alias_resolve'},
        {'residual_id': 'R072', 'name': 'trajectory_subject_underrecorded', 'priority': round(trajectory_subject_underrecorded, 6), 'patch': 'micro_patch_subject_capture'},
        {'residual_id': 'R073', 'name': 'symbol_protocol_reification_risk', 'priority': round(symbol_overlay_reification, 6), 'patch': 'micro_patch_overlay_demote'},
        {'residual_id': 'R074', 'name': 'material_symbol_alignment_prep_gap', 'priority': round(material_alignment_prep_gap, 6), 'patch': 'micro_patch_protocol_embedding'},
    ])
    queue.sort(key=lambda row: (-row['priority'], row['residual_id']))
    return queue


def execute_parallel_micro_patches(
    metrics: Dict[str, float],
    queue: List[Dict[str, Any]],
    meta_neural: Dict[str, Any] | None = None,
    info_chain: Dict[str, Any] | None = None,
    material_operator: Dict[str, Any] | None = None,
    backfill: Dict[str, Any] | None = None,
    focus_guard: Dict[str, Any] | None = None,
    top_k: int = 6,
) -> Dict[str, Any]:
    patched = deepcopy(metrics)
    meta_patched = deepcopy(meta_neural) if meta_neural is not None else {'diagnostic_metrics': {}}
    info_patched = deepcopy(info_chain) if info_chain is not None else {'completeness': {}, 'alignment_score': 1.0}
    operator_patched = deepcopy(material_operator) if material_operator is not None else {'operator_alignment_score': 1.0, 'overdelegation_risk': 0.0}
    backfill_patched = deepcopy(backfill) if backfill is not None else {'task_count': 0, 'backfill_strength': 0.0, 'tasks': []}
    applied: List[Dict[str, Any]] = []
    supportive_cap = int((focus_guard or {}).get('allowed_supportive_repairs_per_cycle', top_k))
    effective_top_k = min(top_k, supportive_cap)
    for row in queue[:effective_top_k]:
        patch = row['patch']
        if row['priority'] <= 0:
            continue
        before = {
            'metrics': deepcopy(patched),
            'meta_neural': deepcopy(meta_patched),
            'information_chain': deepcopy(info_patched),
            'material_operator': deepcopy(operator_patched),
            'backfill': deepcopy(backfill_patched),
        }
        if patch == 'micro_patch_margin_hardening':
            patched['classification_margin'] = round(patched['classification_margin'] + 0.08, 6)
        elif patch == 'micro_patch_alignment':
            patched['alignment_gap'] = round(max(0.0, patched['alignment_gap'] - 0.09), 6)
            patched['classification_margin'] = round(patched['classification_margin'] + 0.03, 6)
        elif patch == 'micro_patch_origin_gate':
            patched['shell_stress'] = round(max(0.0, patched['shell_stress'] - 0.07), 6)
            patched['alignment_gap'] = round(max(0.0, patched['alignment_gap'] - 0.03), 6)
        elif patch == 'micro_patch_transport':
            patched['transport_coherence'] = round(min(1.0, patched['transport_coherence'] + 0.11), 6)
            patched['classification_margin'] = round(patched['classification_margin'] + 0.02, 6)
        elif patch == 'micro_patch_temporal_stitch':
            patched['temporal_continuity'] = round(min(1.0, patched.get('temporal_continuity', 1.0) + 0.12), 6)
            patched['classification_margin'] = round(patched['classification_margin'] + 0.02, 6)
        elif patch == 'micro_patch_measurement_reanchor':
            patched['measurement_capture'] = round(min(1.0, patched.get('measurement_capture', 0.0) + 0.12), 6)
            patched['substrate_record_gap'] = round(max(0.0, patched.get('substrate_record_gap', 0.0) - 0.10), 6)
            patched['observability_capture'] = round(min(1.0, patched.get('observability_capture', 0.0) + 0.05), 6)
        elif patch == 'micro_patch_substrate_carryover':
            patched['information_retention_ratio'] = round(min(1.0, patched.get('information_retention_ratio', 1.0) + 0.10), 6)
            patched['information_leakage_ratio'] = round(max(0.0, patched.get('information_leakage_ratio', 0.0) - 0.08), 6)
            patched['latent_remainder_ratio'] = round(max(0.0, patched.get('latent_remainder_ratio', 0.0) - 0.06), 6)
            patched['temporal_continuity'] = round(min(1.0, patched.get('temporal_continuity', 1.0) + 0.06), 6)
        elif patch == 'micro_patch_observability_rebalance':
            patched['observability_capture'] = round(min(1.0, patched.get('observability_capture', 0.0) + 0.10), 6)
            patched['classification_margin'] = round(patched['classification_margin'] + 0.03, 6)
            patched['latent_remainder_ratio'] = round(max(0.0, patched.get('latent_remainder_ratio', 0.0) - 0.04), 6)
        elif patch == 'micro_patch_tk_exception_tag':
            patched['tk_exception_pressure'] = round(max(0.0, patched.get('tk_exception_pressure', 0.0) - 0.08), 6)
            patched['substrate_record_gap'] = round(max(0.0, patched.get('substrate_record_gap', 0.0) - 0.03), 6)
        elif patch == 'micro_patch_tk_freeze_gate':
            patched['tk_exception_pressure'] = round(max(0.0, patched.get('tk_exception_pressure', 0.0) - 0.12), 6)
            patched['tk_freeze_gate_engaged'] = True
        elif patch == 'micro_patch_add_meta_units':
            dm = meta_patched.setdefault('diagnostic_metrics', {})
            dm['meta_capacity_margin'] = round(float(dm.get('meta_capacity_margin', 0.0)) + 0.65, 6)
            meta_patched['total_information_capacity'] = round(float(meta_patched.get('total_information_capacity', 0.0)) + 0.65, 6)
            meta_patched['capacity_satisfied'] = meta_patched['total_information_capacity'] >= meta_patched['unit_information_target']['effective_target']
        elif patch == 'micro_patch_mirror_rebalance':
            dm = meta_patched.setdefault('diagnostic_metrics', {})
            dm['mirror_pool_load_ratio'] = round(max(0.0, float(dm.get('mirror_pool_load_ratio', 0.0)) - 0.10), 6)
            meta_patched['mirror_pool_load_ratio'] = dm['mirror_pool_load_ratio']
            meta_patched['mirror_capture_total'] = round(max(0.0, float(meta_patched.get('mirror_capture_total', 0.0)) - 0.18), 6)
        elif patch == 'micro_patch_recursive_weight_clamp':
            dm = meta_patched.setdefault('diagnostic_metrics', {})
            dm['recursive_weight_pressure'] = round(max(0.0, float(dm.get('recursive_weight_pressure', 0.0)) - 0.06), 6)
            meta_patched['recursive_weight_pressure'] = dm['recursive_weight_pressure']
            meta_patched['pulse_inductance_match_score'] = round(min(1.0, float(meta_patched.get('pulse_inductance_match_score', 0.0)) + 0.04), 6)
        elif patch == 'micro_patch_reader_realign':
            patched['observability_capture'] = round(min(1.0, patched.get('observability_capture', 0.0) + 0.08), 6)
            patched['classification_margin'] = round(patched['classification_margin'] + 0.03, 6)
        elif patch == 'micro_patch_audit_hold':
            patched['shell_stress'] = round(max(0.0, patched.get('shell_stress', 0.0) - 0.04), 6)
            patched['tk_exception_pressure'] = round(max(0.0, patched.get('tk_exception_pressure', 0.0) - 0.05), 6)
            patched['audit_hold_applied'] = True
        elif patch == 'micro_patch_stage2_subordination':
            dm = meta_patched.setdefault('diagnostic_metrics', {})
            dm['recursive_weight_pressure'] = round(max(0.0, float(dm.get('recursive_weight_pressure', 0.0)) - 0.05), 6)
            meta_patched['recursive_weight_pressure'] = dm['recursive_weight_pressure']
            meta_patched['carrier_authority'] = 'subordinate'
            meta_patched['independent_promotion_allowed'] = False
        elif patch == 'micro_patch_info_chain_backfill':
            comp = info_patched.setdefault('completeness', {})
            for key in ['bottom_completeness', 'process_completeness', 'readout_completeness', 'protocol_completeness']:
                comp[key] = round(min(1.0, float(comp.get(key, 1.0)) + 0.06), 6)
            info_patched['alignment_score'] = round(min(1.0, float(info_patched.get('alignment_score', 1.0)) + 0.04), 6)
            patched['measurement_capture'] = round(min(1.0, patched.get('measurement_capture', 0.0) + 0.04), 6)
            patched['observability_capture'] = round(min(1.0, patched.get('observability_capture', 0.0) + 0.04), 6)
        elif patch == 'micro_patch_stage1_stage2_realign':
            info_patched['alignment_score'] = round(min(1.0, float(info_patched.get('alignment_score', 1.0)) + 0.08), 6)
            operator_patched['operator_alignment_score'] = round(min(1.0, float(operator_patched.get('operator_alignment_score', 1.0)) + 0.05), 6)
            patched['transport_coherence'] = round(min(1.0, patched.get('transport_coherence', 0.0) + 0.05), 6)
        elif patch == 'micro_patch_operator_delegation_clamp':
            operator_patched['overdelegation_risk'] = round(max(0.0, float(operator_patched.get('overdelegation_risk', 0.0)) - 0.08), 6)
            operator_patched['operator_alignment_score'] = round(min(1.0, float(operator_patched.get('operator_alignment_score', 1.0)) + 0.05), 6)
            meta_patched['carrier_authority'] = 'subordinate'
            meta_patched['independent_promotion_allowed'] = False
        elif patch == 'micro_patch_backfill_bundle':
            backfill_patched['task_count'] = max(0, int(backfill_patched.get('task_count', 0)) - 1)
            backfill_patched['backfill_strength'] = round(max(0.0, float(backfill_patched.get('backfill_strength', 0.0)) - 0.08), 6)
            if backfill_patched.get('tasks'):
                backfill_patched['tasks'] = backfill_patched['tasks'][:-1]
        elif patch == 'micro_patch_operator_budget':
            operator_patched['overdelegation_risk'] = round(max(0.0, float(operator_patched.get('overdelegation_risk', 0.0)) - 0.12), 6)
            operator_patched['operator_alignment_score'] = round(min(1.0, float(operator_patched.get('operator_alignment_score', 1.0)) + 0.06), 6)
            bs = operator_patched.setdefault('budget_surface', {})
            bs['allowed_budget'] = round(float(bs.get('allowed_budget', 0.0)) * 0.98, 6)
        elif patch == 'micro_patch_carrier_lag':
            operator_patched['operator_alignment_score'] = round(min(1.0, float(operator_patched.get('operator_alignment_score', 1.0)) + 0.04), 6)
            patched['transport_coherence'] = round(min(1.0, patched.get('transport_coherence', 0.0) + 0.03), 6)
        elif patch == 'micro_patch_scale_hold':
            backfill_patched['continuation_mode'] = 'guided-continuation'
            backfill_patched['backfill_strength'] = round(max(0.0, float(backfill_patched.get('backfill_strength', 0.0)) - 0.04), 6)
            operator_patched['operator_alignment_score'] = round(min(1.0, float(operator_patched.get('operator_alignment_score', 1.0)) + 0.02), 6)
        elif patch == 'micro_patch_backfill_priority':
            if backfill_patched.get('tasks'):
                backfill_patched['tasks'] = sorted(backfill_patched['tasks'], key=lambda row: (0 if row.get('priority_lane') == 'critical' else 1, -row.get('deficit', 0.0), row.get('axis', '')))
            backfill_patched['backfill_strength'] = round(max(0.0, float(backfill_patched.get('backfill_strength', 0.0)) - 0.03), 6)
        elif patch == 'micro_patch_operator_stagger':
            operator_patched['operator_alignment_score'] = round(min(1.0, float(operator_patched.get('operator_alignment_score', 1.0)) + 0.03), 6)
            operator_patched['delegation_ratio'] = round(max(0.0, float(operator_patched.get('delegation_ratio', 0.0)) - 0.04), 6)
            bs = operator_patched.setdefault('budget_surface', {})
            bs['allowed_budget'] = round(float(bs.get('allowed_budget', 0.0)) * 0.99, 6)
        elif patch == 'micro_patch_release_tier_disambiguation':
            info_patched['alignment_score'] = round(min(1.0, float(info_patched.get('alignment_score', 1.0)) + 0.02), 6)
            operator_patched['operator_alignment_score'] = round(min(1.0, float(operator_patched.get('operator_alignment_score', 1.0)) + 0.03), 6)
            backfill_patched['backfill_strength'] = round(max(0.0, float(backfill_patched.get('backfill_strength', 0.0)) - 0.03), 6)
        elif patch == 'micro_patch_budget_ladder_balance':
            operator_patched['delegation_ratio'] = round(max(0.0, float(operator_patched.get('delegation_ratio', 0.0)) - 0.05), 6)
            operator_patched['overdelegation_risk'] = round(max(0.0, float(operator_patched.get('overdelegation_risk', 0.0)) - 0.05), 6)
            backfill_patched['task_count'] = max(0, int(backfill_patched.get('task_count', 0)) - 1)
            backfill_patched['backfill_strength'] = round(max(0.0, float(backfill_patched.get('backfill_strength', 0.0)) - 0.02), 6)
        elif patch == 'micro_patch_hold_exit_probe':
            info_patched['alignment_score'] = round(min(1.0, float(info_patched.get('alignment_score', 1.0)) + 0.02), 6)
            patched['transport_coherence'] = round(min(1.0, patched.get('transport_coherence', 0.0) + 0.02), 6)
            backfill_patched['backfill_strength'] = round(max(0.0, float(backfill_patched.get('backfill_strength', 0.0)) - 0.02), 6)
        elif patch == 'micro_patch_focus_guard':
            backfill_patched['backfill_strength'] = round(max(0.0, float(backfill_patched.get('backfill_strength', 0.0)) - 0.02), 6)
            operator_patched['delegation_ratio'] = round(max(0.0, float(operator_patched.get('delegation_ratio', 0.0)) - 0.02), 6)
        elif patch == 'micro_patch_subject_capture':
            patched['measurement_capture'] = round(min(1.0, patched.get('measurement_capture', 0.0) + 0.05), 6)
            patched['observability_capture'] = round(min(1.0, patched.get('observability_capture', 0.0) + 0.05), 6)
            patched['temporal_continuity'] = round(min(1.0, patched.get('temporal_continuity', 1.0) + 0.04), 6)
            info_patched['alignment_score'] = round(min(1.0, float(info_patched.get('alignment_score', 1.0)) + 0.03), 6)
        elif patch == 'micro_patch_overlay_demote':
            patched['symbol_overlay_reification_guard'] = True
            patched['classification_margin'] = round(max(0.0, patched.get('classification_margin', 0.0) - 0.0), 6)
        elif patch == 'micro_patch_protocol_embedding':
            info_patched['alignment_score'] = round(min(1.0, float(info_patched.get('alignment_score', 1.0)) + 0.02), 6)
            patched['transport_coherence'] = round(min(1.0, patched.get('transport_coherence', 0.0) + 0.03), 6)
            patched['observability_capture'] = round(min(1.0, patched.get('observability_capture', 0.0) + 0.02), 6)
        elif patch == 'micro_patch_issue_board_compaction':
            backfill_patched['task_count'] = max(0, int(backfill_patched.get('task_count', 0)) - 1)
            if backfill_patched.get('tasks'):
                backfill_patched['tasks'] = sorted(backfill_patched['tasks'], key=lambda row: (-float(row.get('deficit', 0.0)), row.get('axis', '')))[:max(1, len(backfill_patched['tasks']) - 1)]
        elif patch == 'micro_patch_release_upgrade_path':
            info_patched['alignment_score'] = round(min(1.0, float(info_patched.get('alignment_score', 1.0)) + 0.015), 6)
            operator_patched['operator_alignment_score'] = round(min(1.0, float(operator_patched.get('operator_alignment_score', 1.0)) + 0.015), 6)
        elif patch == 'micro_patch_direct_chain_bind':
            patched['measurement_capture'] = round(min(1.0, patched.get('measurement_capture', 0.0) + 0.03), 6)
            patched['transport_coherence'] = round(min(1.0, patched.get('transport_coherence', 0.0) + 0.03), 6)
            operator_patched['operator_alignment_score'] = round(min(1.0, float(operator_patched.get('operator_alignment_score', 1.0)) + 0.02), 6)
        elif patch == 'micro_patch_state_mapping':
            patched['observability_capture'] = round(min(1.0, patched.get('observability_capture', 0.0) + 0.03), 6)
            patched['classification_margin'] = round(patched.get('classification_margin', 0.0) + 0.02, 6)
        elif patch == 'micro_patch_operator_binding':
            operator_patched['operator_alignment_score'] = round(min(1.0, float(operator_patched.get('operator_alignment_score', 1.0)) + 0.03), 6)
            operator_patched['overdelegation_risk'] = round(max(0.0, float(operator_patched.get('overdelegation_risk', 0.0)) - 0.03), 6)
        elif patch == 'micro_patch_behavior_alignment':
            patched['classification_margin'] = round(min(1.0, patched.get('classification_margin', 0.0) + 0.03), 6)
            patched['transport_coherence'] = round(min(1.0, patched.get('transport_coherence', 0.0) + 0.03), 6)
        elif patch == 'micro_patch_mask_stabilization':
            patched['observability_capture'] = round(min(1.0, patched.get('observability_capture', 0.0) + 0.04), 6)
            patched['measurement_capture'] = round(min(1.0, patched.get('measurement_capture', 0.0) + 0.04), 6)
            patched['latent_remainder_ratio'] = round(max(0.0, patched.get('latent_remainder_ratio', 0.0) - 0.03), 6)
        elif patch == 'micro_patch_isolation_clamp':
            operator_patched['delegation_ratio'] = round(max(0.0, float(operator_patched.get('delegation_ratio', 0.0)) - 0.02), 6)
            operator_patched['overdelegation_risk'] = round(max(0.0, float(operator_patched.get('overdelegation_risk', 0.0)) - 0.02), 6)
        elif patch == 'micro_patch_description_stabilize':
            patched['classification_margin'] = round(patched.get('classification_margin', 0.0) + 0.01, 6)
            patched['transport_coherence'] = round(min(1.0, patched.get('transport_coherence', 0.0) + 0.02), 6)
        elif patch == 'micro_patch_shell_descriptor_realign':
            patched['shell_stress'] = round(min(1.0, patched.get('shell_stress', 0.0) + 0.03), 6)
            patched['alignment_gap'] = round(max(0.0, patched.get('alignment_gap', 0.0) - 0.02), 6)
        elif patch == 'micro_patch_model_family_cluster':
            patched['observability_capture'] = round(min(1.0, patched.get('observability_capture', 0.0) + 0.02), 6)
            patched['latent_remainder_ratio'] = round(max(0.0, patched.get('latent_remainder_ratio', 0.0) - 0.01), 6)
        elif patch == 'micro_patch_history_carryover_probe':
            patched['latent_remainder_ratio'] = round(min(1.0, patched.get('latent_remainder_ratio', 0.0) + 0.06), 6)
            patched['information_retention_ratio'] = round(min(1.0, patched.get('information_retention_ratio', 1.0) + 0.04), 6)
            patched['shell_stress'] = round(patched.get('shell_stress', 0.0) + 0.05, 6)
        elif patch == 'micro_patch_carryover_binding':
            patched['alignment_gap'] = round(max(0.0, patched.get('alignment_gap', 0.0) - 0.03), 6)
            patched['temporal_continuity'] = round(min(1.0, patched.get('temporal_continuity', 1.0) + 0.04), 6)
            patched['measurement_capture'] = round(min(1.0, patched.get('measurement_capture', 0.0) + 0.03), 6)
        elif patch == 'micro_patch_standard_unify':
            patched['classification_margin'] = round(min(1.0, patched.get('classification_margin', 0.0) + 0.01), 6)
            patched['temporal_continuity'] = round(min(1.0, patched.get('temporal_continuity', 1.0) + 0.02), 6)
        elif patch == 'micro_patch_trajectory_capacity':
            meta_patched.setdefault('diagnostic_metrics', {})
            meta_patched['diagnostic_metrics']['meta_capacity_margin'] = round(float(meta_patched['diagnostic_metrics'].get('meta_capacity_margin', 0.0)) + 0.12, 6)
            patched['information_retention_ratio'] = round(min(1.0, patched.get('information_retention_ratio', 1.0) + 0.03), 6)
            patched['latent_remainder_ratio'] = round(max(0.0, patched.get('latent_remainder_ratio', 0.0) - 0.02), 6)
        elif patch == 'micro_patch_shortcut_gate':
            patched['temporal_continuity'] = round(min(1.0, patched.get('temporal_continuity', 1.0) + 0.01), 6)
            patched['observability_capture'] = round(min(1.0, patched.get('observability_capture', 0.0) + 0.02), 6)

        effect = {
            'patch': patch,
            'residual_id': row['residual_id'],
            'before': before,
            'after': {
                'metrics': deepcopy(patched),
                'meta_neural': deepcopy(meta_patched),
                'information_chain': deepcopy(info_patched),
                'material_operator': deepcopy(operator_patched),
                'backfill': deepcopy(backfill_patched),
            },
        }
        applied.append(effect)

    summary = {
        'margin_gain': round(patched['classification_margin'] - metrics['classification_margin'], 6),
        'alignment_relief': round(metrics['alignment_gap'] - patched['alignment_gap'], 6),
        'shell_stress_relief': round(metrics['shell_stress'] - patched['shell_stress'], 6),
        'transport_gain': round(patched['transport_coherence'] - metrics['transport_coherence'], 6),
        'temporal_gain': round(patched.get('temporal_continuity', 1.0) - metrics.get('temporal_continuity', 1.0), 6),
        'record_gap_relief': round(metrics.get('substrate_record_gap', 0.0) - patched.get('substrate_record_gap', 0.0), 6),
        'retention_gain': round(patched.get('information_retention_ratio', 1.0) - metrics.get('information_retention_ratio', 1.0), 6),
        'latent_remainder_relief': round(metrics.get('latent_remainder_ratio', 0.0) - patched.get('latent_remainder_ratio', 0.0), 6),
        'tk_exception_relief': round(metrics.get('tk_exception_pressure', 0.0) - patched.get('tk_exception_pressure', 0.0), 6),
        'meta_capacity_gain': round(float(meta_patched.get('diagnostic_metrics', {}).get('meta_capacity_margin', 0.0)) - float((meta_neural or {'diagnostic_metrics': {}}).get('diagnostic_metrics', {}).get('meta_capacity_margin', 0.0)), 6),
        'mirror_pool_relief': round(float((meta_neural or {'diagnostic_metrics': {}}).get('diagnostic_metrics', {}).get('mirror_pool_load_ratio', 0.0)) - float(meta_patched.get('diagnostic_metrics', {}).get('mirror_pool_load_ratio', 0.0)), 6),
        'recursive_weight_relief': round(float((meta_neural or {'diagnostic_metrics': {}}).get('diagnostic_metrics', {}).get('recursive_weight_pressure', 0.0)) - float(meta_patched.get('diagnostic_metrics', {}).get('recursive_weight_pressure', 0.0)), 6),
        'reader_alignment_gain': round(patched.get('observability_capture', 0.0) - metrics.get('observability_capture', 0.0), 6),
        'audit_hold_relief': round(metrics.get('tk_exception_pressure', 0.0) - patched.get('tk_exception_pressure', 0.0), 6),
        'information_chain_gain': round(float(info_patched.get('alignment_score', 1.0)) - float((info_chain or {'alignment_score': 1.0}).get('alignment_score', 1.0)), 6),
        'operator_alignment_gain': round(float(operator_patched.get('operator_alignment_score', 1.0)) - float((material_operator or {'operator_alignment_score': 1.0}).get('operator_alignment_score', 1.0)), 6),
        'operator_overdelegation_relief': round(float((material_operator or {'overdelegation_risk': 0.0}).get('overdelegation_risk', 0.0)) - float(operator_patched.get('overdelegation_risk', 0.0)), 6),
        'backfill_bundle_relief': round(float((backfill or {'backfill_strength': 0.0}).get('backfill_strength', 0.0)) - float(backfill_patched.get('backfill_strength', 0.0)), 6),
        'operator_stagger_relief': round(float((material_operator or {'delegation_ratio': 0.0}).get('delegation_ratio', 0.0)) - float(operator_patched.get('delegation_ratio', 0.0)), 6),
        'release_tier_disambiguation_gain': round(float(info_patched.get('alignment_score', 1.0)) - float((info_chain or {'alignment_score': 1.0}).get('alignment_score', 1.0)), 6),
        'release_budget_balance_relief': round(float((material_operator or {'delegation_ratio': 0.0}).get('delegation_ratio', 0.0)) - float(operator_patched.get('delegation_ratio', 0.0)), 6),
        'hold_exit_probe_gain': round(float((backfill or {'backfill_strength': 0.0}).get('backfill_strength', 0.0)) - float(backfill_patched.get('backfill_strength', 0.0)), 6),
        'trajectory_capacity_gain': round(float(meta_patched.get('diagnostic_metrics', {}).get('meta_capacity_margin', 0.0)) - float((meta_neural or {'diagnostic_metrics': {}}).get('diagnostic_metrics', {}).get('meta_capacity_margin', 0.0)), 6),
        'supportive_repairs_applied': len(applied),
    }
    return {
        'applied_patches': applied,
        'patched_metrics': patched,
        'patched_meta_neural': meta_patched,
        'patched_information_chain': info_patched,
        'patched_material_operator': operator_patched,
        'patched_backfill': backfill_patched,
        'summary': summary,
    }
