from __future__ import annotations
import json
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict

def _project_root() -> Path: return Path(__file__).resolve().parents[3]
def _registry_path(filename: str) -> Path:
    path = _project_root() / 'registry' / filename
    if not path.exists(): raise FileNotFoundError(path)
    return path
@lru_cache(maxsize=None)
def _load(filename: str) -> Dict[str, Any]: return json.loads(_registry_path(filename).read_text(encoding='utf-8'))
@lru_cache(maxsize=None)
def load_substrate_registry() -> Dict[str, Any]: return _load('substrate_tk_v229.json')
@lru_cache(maxsize=None)
def load_transfer_registry() -> Dict[str, Any]: return _load('substrate_transfer_xk_v229.json')
@lru_cache(maxsize=None)
def load_origin_registry() -> Dict[str, Any]: return _load('origin_ok_v230.json')
@lru_cache(maxsize=None)
def load_semantic_registry() -> Dict[str, Any]: return _load('semantic_pk_v230.json')
@lru_cache(maxsize=None)
def load_residual_registry() -> Dict[str, Any]: return _load('residual_rk_v230.json')
@lru_cache(maxsize=None)
def load_layer_policy_registry() -> Dict[str, Any]: return _load('layer_policy_v229.json')
@lru_cache(maxsize=None)
def load_tk_exception_registry() -> Dict[str, Any]: return _load('tk_exception_v229.json')
@lru_cache(maxsize=None)
def load_meta_neural_registry() -> Dict[str, Any]: return _load('meta_neural_v229.json')
@lru_cache(maxsize=None)
def load_reader_audit_registry() -> Dict[str, Any]: return _load('stage2_reader_audit_v229.json')
@lru_cache(maxsize=None)
def load_information_chain_registry() -> Dict[str, Any]: return _load('stage2_information_chain_v229.json')
@lru_cache(maxsize=None)
def load_focus_registry() -> Dict[str, Any]: return _load('stage2_focus_v229.json')
@lru_cache(maxsize=None)
def load_direct_chain_registry() -> Dict[str, Any]: return _load('stage2_direct_chain_v229.json')
@lru_cache(maxsize=None)
def load_description_search_registry() -> Dict[str, Any]: return _load('stage2_description_search_v229.json')
@lru_cache(maxsize=None)
def load_sidecar_probe_registry() -> Dict[str, Any]: return _load('stage2_sidecar_probe_v229.json')
@lru_cache(maxsize=None)
def load_description_alignment_registry() -> Dict[str, Any]: return _load('stage2_description_alignment_v229.json')
@lru_cache(maxsize=None)
def load_history_probe_registry() -> Dict[str, Any]: return _load('stage2_history_probe_v229.json')

@lru_cache(maxsize=None)
def load_trajectory_binding_registry() -> Dict[str, Any]: return _load('stage2_trajectory_binding_v229.json')

@lru_cache(maxsize=None)
def load_trajectory_backfill_registry() -> Dict[str, Any]: return _load('stage2_trajectory_backfill_v229.json')
@lru_cache(maxsize=None)
def load_trajectory_release_registry() -> Dict[str, Any]: return _load('stage2_trajectory_release_v229.json')

@lru_cache(maxsize=None)
def load_semantic_standard_registry() -> Dict[str, Any]: return _load('stage2_semantic_standard_v229.json')
@lru_cache(maxsize=None)
def load_semantic_family_surface_registry() -> Dict[str, Any]: return _load('stage2_semantic_family_surface_v229.json')

@lru_cache(maxsize=None)
def load_trajectory_subject_registry() -> Dict[str, Any]: return _load('stage2_trajectory_subject_v229.json')


@lru_cache(maxsize=None)
def load_trajectory_subject_formalization_registry() -> Dict[str, Any]: return _load('stage2_trajectory_subject_formalization_v229.json')

@lru_cache(maxsize=None)
def load_historical_backtest_registry() -> Dict[str, Any]: return _load('stage2_historical_backtest_v229.json')

@lru_cache(maxsize=None)
def load_semantic_chain_archive_registry() -> Dict[str, Any]: return _load('stage2_semantic_chain_archive_v229.json')

@lru_cache(maxsize=None)
def load_historical_priority_registry() -> Dict[str, Any]: return _load('stage2_historical_priority_v229.json')
@lru_cache(maxsize=None)
def load_degradation_promotion_registry() -> Dict[str, Any]: return _load('stage2_degradation_promotion_v229.json')
@lru_cache(maxsize=None)
def load_semantic_family_binding_registry() -> Dict[str, Any]: return _load('stage2_semantic_family_binding_v229.json')
@lru_cache(maxsize=None)
def load_historical_family_binding_registry() -> Dict[str, Any]: return _load('stage2_historical_family_binding_v229.json')
@lru_cache(maxsize=None)
def load_family_remediation_registry() -> Dict[str, Any]: return _load('stage2_family_remediation_v230.json')
@lru_cache(maxsize=None)
def load_bounded_execution_gate_registry() -> Dict[str, Any]: return _load('stage2_bounded_execution_gate_v231.json')
@lru_cache(maxsize=None)
def load_followup_packet_derivation_registry() -> Dict[str, Any]: return _load('stage2_followup_packet_derivation_v232.json')
@lru_cache(maxsize=None)
def load_parallel_coupled_launch_registry() -> Dict[str, Any]: return _load('stage2_parallel_coupled_launch_v233.json')
@lru_cache(maxsize=None)
def load_parallel_historical_review_registry() -> Dict[str, Any]: return _load('stage2_parallel_historical_review_v234.json')
@lru_cache(maxsize=None)
def load_parallel_issue_routing_registry() -> Dict[str, Any]: return _load('stage2_parallel_issue_routing_v235.json')
@lru_cache(maxsize=None)
def load_parallel_execution_wave_plan_registry() -> Dict[str, Any]: return _load('stage2_parallel_execution_wave_plan_v236.json')
@lru_cache(maxsize=None)
def load_parallel_execution_writeback_acceptance_registry() -> Dict[str, Any]: return _load('stage2_parallel_execution_writeback_acceptance_v237.json')
@lru_cache(maxsize=None)
def load_governed_case_record_archive_registry() -> Dict[str, Any]: return _load('stage2_governed_case_record_archive_v238.json')
@lru_cache(maxsize=None)
def load_event_driven_replay_ledger_registry() -> Dict[str, Any]: return _load('stage2_event_driven_replay_ledger_v239.json')
@lru_cache(maxsize=None)
def load_mainline_completion_robustness_validation_registry() -> Dict[str, Any]: return _load('stage2_mainline_completion_robustness_validation_v240.json')
@lru_cache(maxsize=None)
def load_completion_handoff_operational_watch_registry() -> Dict[str, Any]: return _load('stage2_completion_handoff_operational_watch_v241.json')
@lru_cache(maxsize=None)
def load_stage_completion_transition_guard_registry() -> Dict[str, Any]: return _load('stage2_stage_completion_transition_guard_v242.json')

def registry_snapshot() -> Dict[str, Any]:
    return {
        'substrate': load_substrate_registry(),
        'transfer': load_transfer_registry(),
        'origin': load_origin_registry(),
        'semantic': load_semantic_registry(),
        'residual': load_residual_registry(),
        'layer_policy': load_layer_policy_registry(),
        'tk_exception': load_tk_exception_registry(),
        'meta_neural': load_meta_neural_registry(),
        'reader_audit': load_reader_audit_registry(),
        'information_chain': load_information_chain_registry(),
        'focus': load_focus_registry(),
        'direct_chain': load_direct_chain_registry(),
        'description_search': load_description_search_registry(),
        'description_alignment': load_description_alignment_registry(),
        'history_probe': load_history_probe_registry(),
        'semantic_standard': load_semantic_standard_registry(),
        'trajectory_binding': load_trajectory_binding_registry(),
        'trajectory_backfill': load_trajectory_backfill_registry(),
        'trajectory_release': load_trajectory_release_registry(),
        'semantic_family_surface': load_semantic_family_surface_registry(),
        'semantic_chain_archive': load_semantic_chain_archive_registry(),
        'historical_backtest': load_historical_backtest_registry(),
        'historical_priority': load_historical_priority_registry(),
        'degradation_promotion': load_degradation_promotion_registry(),
        'semantic_family_binding': load_semantic_family_binding_registry(),
        'historical_family_binding': load_historical_family_binding_registry(),
        'family_remediation': load_family_remediation_registry(),
        'bounded_execution_gate': load_bounded_execution_gate_registry(),
        'followup_packet_derivation': load_followup_packet_derivation_registry(),
        'parallel_coupled_launch': load_parallel_coupled_launch_registry(),
        'parallel_historical_review': load_parallel_historical_review_registry(),
        'parallel_issue_routing': load_parallel_issue_routing_registry(),
        'parallel_execution_wave_plan': load_parallel_execution_wave_plan_registry(),
        'parallel_execution_writeback_acceptance': load_parallel_execution_writeback_acceptance_registry(),
        'governed_case_record_archive': load_governed_case_record_archive_registry(),
        'event_driven_replay_ledger': load_event_driven_replay_ledger_registry(),
        'mainline_completion_robustness_validation': load_mainline_completion_robustness_validation_registry(),
        'completion_handoff_operational_watch': load_completion_handoff_operational_watch_registry(),
        'stage_completion_transition_guard': load_stage_completion_transition_guard_registry(),
        'trajectory_subject': load_trajectory_subject_registry(),
        'trajectory_subject_formalization': load_trajectory_subject_formalization_registry(),
        'sidecar_probe': load_sidecar_probe_registry(),
    }
