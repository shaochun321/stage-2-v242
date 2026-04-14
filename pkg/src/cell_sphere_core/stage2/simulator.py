from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Dict, List

from .config import build_state, load_stage2_config
from .coupling import index_couplings, transfer
from .information_chain_alignment import build_information_chain_alignment
from .information_chain_backfill import build_information_chain_backfill
from .material_operator_carrier import build_material_operator_carrier
from .stage2_scaling_gate import build_stage2_scaling_gate
from .construction_focus_guard import build_construction_focus_guard
from .direct_chain_contract import build_direct_chain_contract
from .semantic_behavior_probe import build_sidecar_probe
from .description_search import build_description_search
from .description_alignment import build_description_alignment
from .history_defined_probe import build_history_defined_probe
from .semantic_standard_candidate import build_semantic_standard_candidate
from .trajectory_standard_binding import build_trajectory_standard_binding
from .trajectory_backfill_binding import build_trajectory_backfill_binding
from .trajectory_release_binding import build_trajectory_release_binding
from .semantic_family_surface import build_semantic_family_surface
from .semantic_family_binding import build_semantic_family_binding
from .historical_family_binding import build_historical_family_binding
from .family_remediation import build_family_remediation
from .bounded_execution_gate import build_bounded_execution_gate
from .followup_packet_derivation import build_followup_packet_derivation
from .parallel_coupled_launch import build_parallel_coupled_launch
from .parallel_historical_review import build_parallel_historical_review
from .parallel_issue_routing import build_parallel_issue_routing
from .parallel_execution_wave_plan import build_parallel_execution_wave_plan
from .parallel_execution_writeback_acceptance import build_parallel_execution_writeback_acceptance
from .governed_case_record_archive import build_governed_case_record_archive
from .event_driven_replay_ledger import build_event_driven_replay_ledger
from .mainline_completion_robustness_validation import build_mainline_completion_robustness_validation
from .completion_handoff_operational_watch import build_completion_handoff_operational_watch
from .stage_completion_transition_guard import build_stage_completion_transition_guard
from .semantic_chain_archive import build_semantic_chain_archive
from .trajectory_subject_record import build_trajectory_subject_record
from .trajectory_subject_formalization import build_trajectory_subject_formalization
from .historical_priority_focus import build_historical_priority_focus
from .degradation_mainline_promotion import build_degradation_mainline_promotion
from .meta_neural_system import build_meta_neural_system
from .metacells import BaseMetaCell, make_metacell
from .parallel_repairs import build_parallel_resolution_queue, execute_parallel_micro_patches
from .policy import PlaceholderPolicy
from .reader_audit_governance import govern_stage2
from .recursive_correspondence import build_recursive_correspondence_trace, build_timeline_entry
from .registries import registry_snapshot
from .semantic_inversion import build_observed_metrics, semantic_projection
from .substrate_trace import build_substrate_trace_entry, metric_overrides_from_substrate
from .substrate_transfer import build_substrate_transition, metric_overrides_from_transition
from .tk_exception import assess_tk_exception, build_tk_exception_policy
from .types import LedgerEvent, PhysicalSignal


class Stage2BranchSimulator:
    def __init__(self, config_path: str | Path | None = None, config: dict | None = None) -> None:
        if config is not None and config_path is not None:
            raise ValueError('Provide either config or config_path, not both')
        self.config = config or load_stage2_config(config_path)
        self.cells: Dict[str, BaseMetaCell] = {}
        self.ledger_events: List[LedgerEvent] = []
        self.couplings = index_couplings(self.config['couplings'])
        self.policy = PlaceholderPolicy(self.config.get('policy'))
        self._build_topology()

    def _build_topology(self) -> None:
        self.cells = {}
        for entry in self.config['cells']:
            state = build_state(entry)
            self.cells[state.name] = make_metacell(state)

    def _step_edge(self, source_name: str, target_name: str) -> None:
        edge = self.couplings[f'{source_name}->{target_name}']
        source = self.cells[source_name].state
        incoming = transfer(source, edge['relation'], gain=float(edge['gain']))
        self.cells[target_name].step(incoming)

    def _lineage_summary(self) -> Dict[str, dict]:
        return {name: asdict(cell.state.lineage) for name, cell in self.cells.items()}

    def run(self, stimulus: PhysicalSignal, steps: int = 4, stimulus_name: str = 'baseline') -> Dict[str, object]:
        self._build_topology()
        self.ledger_events = []
        current = stimulus
        timeline = []
        substrate_timeline = []
        substrate_transition_trace = []
        observed_metrics: Dict[str, float] = {}
        semantic: Dict[str, object] = {}
        last_cell_payload: Dict[str, object] = {}
        for step_index in range(steps):
            self.cells['s0'].step(current)
            self._step_edge('s0', 'o0')
            self._step_edge('o0', 'p0')
            self._step_edge('p0', 'r0')
            self._step_edge('r0', 'b0')
            self._step_edge('b0', 'o0')
            r = self.cells['r0'].state
            event = self.policy.maybe_emit_placeholder_event(r)
            if event is not None:
                self.ledger_events.append(event)
            cell_payload = {name: asdict(cell.state) for name, cell in self.cells.items()}
            last_cell_payload = cell_payload
            observed_metrics = build_observed_metrics(cell_payload, stimulus)
            substrate_entry = build_substrate_trace_entry(
                step_index=step_index,
                cells=cell_payload,
                stimulus=asdict(stimulus),
                metrics=observed_metrics,
                ledger_event_count=len(self.ledger_events),
                prev_entry=substrate_timeline[-1] if substrate_timeline else None,
            )
            substrate_timeline.append(substrate_entry)
            overrides = metric_overrides_from_substrate(substrate_entry)
            if len(substrate_timeline) >= 2:
                transition_entry = build_substrate_transition(substrate_timeline[-2], substrate_timeline[-1], step_index)
                substrate_transition_trace.append(transition_entry)
                overrides.update(metric_overrides_from_transition(transition_entry))
            observed_metrics = build_observed_metrics(cell_payload, stimulus, overrides)
            tk_exception = assess_tk_exception(observed_metrics)
            observed_metrics['tk_exception_pressure'] = round(float(tk_exception['exception_pressure']), 6)
            semantic = semantic_projection(observed_metrics, len(self.ledger_events))
            step_queue = build_parallel_resolution_queue(observed_metrics)
            substrate_timeline[-1]['tk_exception'] = tk_exception
            if substrate_transition_trace:
                substrate_transition_trace[-1]['tk_exception'] = assess_tk_exception({
                    'substrate_record_gap': observed_metrics.get('substrate_record_gap', 0.0),
                    'temporal_continuity': observed_metrics.get('temporal_continuity', 1.0),
                    'observability_capture': observed_metrics.get('observability_capture', 1.0),
                    'information_retention_ratio': observed_metrics.get('information_retention_ratio', 1.0),
                    'latent_remainder_ratio': observed_metrics.get('latent_remainder_ratio', 0.0),
                })
            timeline.append(
                build_timeline_entry(
                    step_index=step_index,
                    metrics=observed_metrics,
                    semantic=semantic,
                    queue=step_queue,
                    ledger_event_count=len(self.ledger_events),
                )
            )
            s = self.cells['s0'].state
            o = self.cells['o0'].state
            p = self.cells['p0'].state
            b = self.cells['b0'].state
            feedback = self.config['feedback']
            current = PhysicalSignal(
                strain=float(feedback['substrate_strain']) * s.signal.strain,
                interface_flux=float(feedback['bridge_flux']) * b.signal.interface_flux,
                carrier_density=float(feedback['relay_density']) * p.signal.carrier_density,
                anchor_potential=float(feedback['anchor_potential']) * o.signal.anchor_potential,
                residual_load=0.0,
                shell0_bias=float(feedback['shell0_bias']) * stimulus.shell0_bias,
            )

        meta_neural_system = build_meta_neural_system(observed_metrics, substrate_timeline[-1])
        pre_queue = build_parallel_resolution_queue(observed_metrics, meta_neural_system)
        stage2_governance = govern_stage2(stimulus_name, observed_metrics, semantic, meta_neural_system, assess_tk_exception(observed_metrics), pre_queue)
        preliminary_operator = build_material_operator_carrier(observed_metrics, meta_neural_system, stage2_governance)
        info_chain_alignment = build_information_chain_alignment(
            observed_metrics,
            semantic,
            stage2_governance,
            meta_neural_system,
            preliminary_operator,
            substrate_timeline[-1],
            substrate_transition_trace[-1] if substrate_transition_trace else None,
        )
        backfill = build_information_chain_backfill(info_chain_alignment, preliminary_operator, stage2_governance)
        material_operator_carrier = build_material_operator_carrier(
            observed_metrics,
            meta_neural_system,
            stage2_governance,
            info_chain_alignment,
            backfill,
        )
        info_chain_alignment = build_information_chain_alignment(
            observed_metrics,
            semantic,
            stage2_governance,
            meta_neural_system,
            material_operator_carrier,
            substrate_timeline[-1],
            substrate_transition_trace[-1] if substrate_transition_trace else None,
        )
        backfill = build_information_chain_backfill(info_chain_alignment, material_operator_carrier, stage2_governance)
        direct_chain_contract = build_direct_chain_contract(
            observed_metrics,
            last_cell_payload,
            meta_neural_system,
            info_chain_alignment,
            material_operator_carrier,
            stage2_governance,
        )
        queue = build_parallel_resolution_queue(
            observed_metrics,
            meta_neural_system,
            info_chain_alignment,
            material_operator_carrier,
            stage2_governance,
            backfill,
            direct_chain_contract,
        )
        stage2_governance = govern_stage2(stimulus_name, observed_metrics, semantic, meta_neural_system, assess_tk_exception(observed_metrics), queue)
        sidecar_probe = build_sidecar_probe(
            stimulus_name,
            observed_metrics,
            semantic,
            stage2_governance,
            info_chain_alignment,
            material_operator_carrier,
            meta_neural_system,
            substrate_timeline[-1],
            direct_chain_contract,
        )
        history_defined_probe = build_history_defined_probe(
            stimulus_name,
            observed_metrics,
            semantic,
            substrate_timeline[-1],
            substrate_transition_trace[-1] if substrate_transition_trace else None,
            meta_neural_system,
            direct_chain_contract,
            sidecar_probe,
        )
        description_search = build_description_search(
            observed_metrics,
            semantic,
            sidecar_probe,
            direct_chain_contract,
        )
        description_alignment = build_description_alignment(
            description_search,
            stage2_governance,
            info_chain_alignment,
            direct_chain_contract,
        )
        semantic_standard_candidate = build_semantic_standard_candidate(
            stimulus_name,
            semantic,
            history_defined_probe,
            description_alignment,
            substrate_timeline,
            meta_neural_system,
        )
        trajectory_binding = build_trajectory_standard_binding(
            semantic_standard_candidate,
            info_chain_alignment,
            direct_chain_contract,
        )
        trajectory_backfill_binding = build_trajectory_backfill_binding(
            trajectory_binding,
            backfill,
            info_chain_alignment,
            direct_chain_contract,
        )
        trajectory_release_binding = build_trajectory_release_binding(
            trajectory_binding,
            trajectory_backfill_binding,
            backfill,
            info_chain_alignment,
        )
        degradation_promotion = build_degradation_mainline_promotion(
            stimulus_name,
            info_chain_alignment,
            direct_chain_contract,
            trajectory_backfill_binding,
            trajectory_release_binding,
        )
        semantic_chain_archive = build_semantic_chain_archive()
        semantic_family_surface = build_semantic_family_surface()
        semantic_family_binding = build_semantic_family_binding(
            semantic_family_surface,
            semantic_chain_archive,
            trajectory_backfill_binding,
            degradation_promotion,
        )
        historical_family_binding = build_historical_family_binding(
            stimulus_name,
            semantic_family_binding,
            trajectory_backfill_binding,
            trajectory_release_binding,
            degradation_promotion,
            semantic_chain_archive,
        )
        family_remediation = build_family_remediation(
            stimulus_name,
            historical_family_binding,
            trajectory_backfill_binding,
            trajectory_release_binding,
            degradation_promotion,
            backfill,
        )
        bounded_execution_gate = build_bounded_execution_gate(
            stimulus_name,
            family_remediation,
            trajectory_backfill_binding,
            trajectory_release_binding,
            info_chain_alignment,
            backfill,
        )
        followup_packet_derivation = build_followup_packet_derivation(
            stimulus_name,
            bounded_execution_gate,
            family_remediation,
            trajectory_backfill_binding,
            info_chain_alignment,
            backfill,
        )
        parallel_coupled_launch = build_parallel_coupled_launch(
            stimulus_name,
            followup_packet_derivation,
            bounded_execution_gate,
            trajectory_backfill_binding,
        )
        parallel_historical_review = build_parallel_historical_review(
            stimulus_name,
            semantic,
            semantic_standard_candidate,
            trajectory_binding,
            trajectory_backfill_binding,
            historical_family_binding,
            family_remediation,
            bounded_execution_gate,
            followup_packet_derivation,
            parallel_coupled_launch,
        )
        parallel_issue_routing = build_parallel_issue_routing(
            stimulus_name,
            parallel_historical_review,
            parallel_coupled_launch,
            followup_packet_derivation,
            bounded_execution_gate,
        )
        parallel_execution_wave_plan = build_parallel_execution_wave_plan(
            stimulus_name,
            parallel_issue_routing,
            parallel_coupled_launch,
            followup_packet_derivation,
            bounded_execution_gate,
        )
        parallel_execution_writeback_acceptance = build_parallel_execution_writeback_acceptance(
            stimulus_name,
            parallel_execution_wave_plan,
            followup_packet_derivation,
            parallel_issue_routing,
        )
        governed_case_record_archive = build_governed_case_record_archive(
            stimulus_name,
            parallel_execution_writeback_acceptance,
            trajectory_backfill_binding,
            historical_family_binding,
            family_remediation,
            followup_packet_derivation,
            info_chain_alignment,
        )
        event_driven_replay_ledger = build_event_driven_replay_ledger(
            stimulus_name,
            governed_case_record_archive,
            parallel_execution_writeback_acceptance,
            parallel_execution_wave_plan,
        )
        mainline_completion_robustness_validation = build_mainline_completion_robustness_validation(
            stimulus_name,
            governed_case_record_archive,
            event_driven_replay_ledger,
            parallel_execution_writeback_acceptance,
        )
        completion_handoff_operational_watch = build_completion_handoff_operational_watch(
            stimulus_name,
            mainline_completion_robustness_validation,
            governed_case_record_archive,
            event_driven_replay_ledger,
        )
        stage_completion_transition_guard = build_stage_completion_transition_guard(
            stimulus_name,
            completion_handoff_operational_watch,
            mainline_completion_robustness_validation,
        )
        trajectory_subject_record = build_trajectory_subject_record(
            stimulus_name,
            observed_metrics,
            substrate_timeline,
            substrate_transition_trace,
            info_chain_alignment,
            semantic_standard_candidate,
            trajectory_binding,
            semantic_chain_archive,
            semantic_family_surface,
        )
        trajectory_subject_formalization = build_trajectory_subject_formalization(
            trajectory_subject_record,
            info_chain_alignment,
            semantic_chain_archive,
        )
        queue = build_parallel_resolution_queue(
            observed_metrics,
            meta_neural=meta_neural_system,
            info_chain=info_chain_alignment,
            material_operator=material_operator_carrier,
            governance=stage2_governance,
            backfill=backfill,
            direct_chain=direct_chain_contract,
            sidecar_probe=sidecar_probe,
            description_search=description_search,
            description_alignment=description_alignment,
            history_defined_probe=history_defined_probe,
            semantic_standard_candidate=semantic_standard_candidate,
            trajectory_binding=trajectory_binding,
            trajectory_backfill_binding=trajectory_backfill_binding,
            trajectory_release_binding=trajectory_release_binding,
            semantic_chain_archive=semantic_chain_archive,
            semantic_family_surface=semantic_family_surface,
            trajectory_subject_record=trajectory_subject_record,
            trajectory_subject_formalization=trajectory_subject_formalization,
            degradation_promotion=degradation_promotion,
            semantic_family_binding=semantic_family_binding,
            family_remediation=family_remediation,
            bounded_execution_gate=bounded_execution_gate,
            followup_packet_derivation=followup_packet_derivation,
            parallel_coupled_launch=parallel_coupled_launch,
            parallel_historical_review=parallel_historical_review,
            parallel_issue_routing=parallel_issue_routing,
            parallel_execution_wave_plan=parallel_execution_wave_plan,
            parallel_execution_writeback_acceptance=parallel_execution_writeback_acceptance,
            governed_case_record_archive=governed_case_record_archive,
            event_driven_replay_ledger=event_driven_replay_ledger,
            mainline_completion_robustness_validation=mainline_completion_robustness_validation,
            completion_handoff_operational_watch=completion_handoff_operational_watch,
            stage_completion_transition_guard=stage_completion_transition_guard,
        )
        stage2_scaling_gate = build_stage2_scaling_gate(
            info_chain_alignment,
            backfill,
            material_operator_carrier,
            stage2_governance,
            queue,
            direct_chain_contract,
            trajectory_binding,
            trajectory_backfill_binding,
            trajectory_release_binding,
            semantic_chain_archive,
        )
        construction_focus_guard = build_construction_focus_guard(
            info_chain_alignment,
            backfill,
            stage2_governance,
            material_operator_carrier,
            stage2_scaling_gate,
            queue,
            direct_chain_contract,
            trajectory_binding,
            trajectory_backfill_binding,
            trajectory_release_binding,
            semantic_chain_archive,
            degradation_promotion,
        )
        patch_execution = execute_parallel_micro_patches(
            observed_metrics,
            queue,
            meta_neural_system,
            info_chain_alignment,
            material_operator_carrier,
            backfill,
            focus_guard=construction_focus_guard,
        )
        simple_work_summary = {
            'what_stage1_is_doing': '继续提供主线基线和物理参考面。',
            'what_stage2_is_doing': '在审计和读取器的约束下，作为承载层尝试接住这些信息。',
            'what_is_still_missing': info_chain_alignment['simple_summary'],
            'what_happens_next': stage2_scaling_gate['simple_summary'],
            'what_is_primary_now': construction_focus_guard['simple_summary'],
            'how_stage1_reaches_stage2': direct_chain_contract['simple_summary'],
            'small_issues_mode': '把细碎问题拆成并行小处理，但不让修复机制变成项目主角。',
            'why_sidecar_exists': sidecar_probe['simple_summary'],
            'how_we_are_describing_hard_cases': description_search['plain_summary'],
            'how_descriptions_enter_governed_language': description_alignment['plain_summary'],
            'how_we_test_history_defined_states': history_defined_probe['simple_summary'],
            'how_we_review_semantic_standard': semantic_standard_candidate['simple_summary'],
            'how_stage2_carries_whole_trajectory': semantic_standard_candidate['regime_assessment']['implication'],
            'how_whole_trajectory_standard_binds_release': trajectory_binding['simple_summary'],
            'how_whole_trajectory_binding_maps_to_backfill': trajectory_backfill_binding['simple_summary'],
            'how_release_upgrade_waits_for_backfill_progress': trajectory_release_binding['simple_summary'],
            'when_degradation_lines_are_temporarily_promoted': degradation_promotion['simple_summary'],
            'how_semantic_symbols_are_archived': semantic_chain_archive['summary']['plain_summary'],
            'how_family_structure_is_recorded': semantic_family_surface['summary']['plain_summary'],
            'how_family_structure_guides_issue_focus': semantic_family_binding['plain_summary'],
            'how_historical_hard_cases_bind_back_to_family_blocks': historical_family_binding['plain_summary'],
            'how_family_priority_turns_into_task_slots': family_remediation['plain_summary'],
            'how_task_slots_turn_into_bounded_execution_packets': bounded_execution_gate['plain_summary'],
            'how_followup_gaps_turn_into_explicit_packets': followup_packet_derivation['plain_summary'],
            'how_parallel_packets_are_coupled_before_any_serial_dive': parallel_coupled_launch['plain_summary'],
            'how_major_historical_issues_are_initially_backtested_and_organized': parallel_historical_review['plain_summary'],
            'how_major_problems_are_routed_for_parallel_handling': parallel_issue_routing['plain_summary'],
            'how_parallel_routes_turn_into_execution_waves': parallel_execution_wave_plan['plain_summary'],
            'how_execution_waves_turn_into_writeback_and_acceptance': parallel_execution_writeback_acceptance['plain_summary'],
            'how_accepted_parallel_results_become_governed_case_records': governed_case_record_archive['plain_summary'],
            'how_governed_records_turn_into_event_driven_replay_ledgers': event_driven_replay_ledger['plain_summary'],
            'how_event_ledgers_turn_into_mainline_completion_and_robustness_validation': mainline_completion_robustness_validation['plain_summary'],
            'how_completed_mainline_turns_into_handoff_and_operational_watch': completion_handoff_operational_watch['plain_summary'],
            'how_the_current_stage_is_sealed_before_shell0_deepening': stage_completion_transition_guard['plain_summary'],
            'how_the_whole_subject_is_recorded': trajectory_subject_record['plain_summary'],
            'why_subject_clarity_stays_bounded_for_now': trajectory_subject_formalization['simple_summary'],
            'what_semantic_and_symbolic_layers_are': '整轨能量-信息主体之上的嵌入协议层，而不是主体本身。',
            'when_snapshot_shortcut_is_ok': semantic_standard_candidate['snapshot_shortcut']['reason'],
            'how_stage2_can_grow': stage2_scaling_gate['release_tier'],
            'how_much_stage2_can_grow_now': stage2_scaling_gate['budget_band'],
        }
        cell_payload = {name: asdict(cell.state) for name, cell in self.cells.items()}
        recursive_trace = build_recursive_correspondence_trace(timeline, substrate_timeline, substrate_transition_trace)
        layer_policy = build_tk_exception_policy()
        return {
            'config': self.config,
            'cells': cell_payload,
            'ledger_events': [asdict(event) for event in self.ledger_events],
            'lineage_summary': self._lineage_summary(),
            'registry_snapshot': registry_snapshot(),
            'layer_policy': layer_policy,
            'tk_exception': assess_tk_exception(observed_metrics),
            'observed_metrics': observed_metrics,
            'semantic_projection': semantic,
            'parallel_resolution_queue': queue,
            'parallel_resolution_summary': patch_execution['summary'],
            'micro_patch_effects': patch_execution,
            'meta_neural_system': meta_neural_system,
            'stage2_governance': stage2_governance,
            'material_operator_carrier': material_operator_carrier,
            'direct_chain_contract': direct_chain_contract,
            'information_chain_alignment': info_chain_alignment,
            'information_chain_backfill': backfill,
            'stage2_scaling_gate': stage2_scaling_gate,
            'construction_focus_guard': construction_focus_guard,
            'sidecar_probe': sidecar_probe,
            'description_search': description_search,
            'description_alignment': description_alignment,
            'history_defined_probe': history_defined_probe,
            'semantic_standard_candidate': semantic_standard_candidate,
            'trajectory_standard_binding': trajectory_binding,
            'trajectory_backfill_binding': trajectory_backfill_binding,
            'trajectory_release_binding': trajectory_release_binding,
            'degradation_mainline_promotion': degradation_promotion,
            'semantic_family_surface': {'version': semantic_family_surface['version'], 'summary': semantic_family_surface['summary'], 'matrix_primary': semantic_family_surface['matrix_primary']},
            'semantic_family_binding': semantic_family_binding,
            'historical_family_binding': historical_family_binding,
            'family_remediation': family_remediation,
            'bounded_execution_gate': bounded_execution_gate,
            'followup_packet_derivation': followup_packet_derivation,
            'parallel_coupled_launch': parallel_coupled_launch,
            'parallel_historical_review': parallel_historical_review,
            'parallel_issue_routing': parallel_issue_routing,
            'parallel_execution_wave_plan': parallel_execution_wave_plan,
            'parallel_execution_writeback_acceptance': parallel_execution_writeback_acceptance,
            'governed_case_record_archive': governed_case_record_archive,
            'event_driven_replay_ledger': event_driven_replay_ledger,
            'mainline_completion_robustness_validation': mainline_completion_robustness_validation,
            'completion_handoff_operational_watch': completion_handoff_operational_watch,
            'stage_completion_transition_guard': stage_completion_transition_guard,
            'semantic_chain_archive': {'version': semantic_chain_archive['version'], 'summary': semantic_chain_archive['summary']},
            'trajectory_subject_record': trajectory_subject_record,
            'trajectory_subject_formalization': trajectory_subject_formalization,
            'simple_work_summary': simple_work_summary,
            'substrate_trace': substrate_timeline,
            'substrate_transition_trace': substrate_transition_trace,
            'state_timeline': timeline,
            'recursive_correspondence_trace': recursive_trace,
        }


def sample_stimuli() -> Dict[str, PhysicalSignal]:
    return {
        'baseline': PhysicalSignal(
            strain=0.2,
            interface_flux=0.1,
            carrier_density=0.08,
            anchor_potential=0.05,
        ),
        'translation_x_pos': PhysicalSignal(
            strain=0.55,
            interface_flux=0.35,
            carrier_density=0.28,
            anchor_potential=0.18,
            shell0_bias=0.05,
        ),
        'translation_x_neg_shell0_placeholder': PhysicalSignal(
            strain=0.58,
            interface_flux=0.34,
            carrier_density=0.18,
            anchor_potential=0.27,
            shell0_bias=0.42,
        ),
    }
