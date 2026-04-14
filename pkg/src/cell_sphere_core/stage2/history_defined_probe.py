from __future__ import annotations

from typing import Any, Dict

from .registries import load_history_probe_registry
from .semantic_inversion import semantic_projection


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def _history_state_score(
    observed_metrics: Dict[str, float],
    semantic: Dict[str, Any],
    substrate_entry: Dict[str, Any],
    transition_entry: Dict[str, Any] | None,
    meta_neural: Dict[str, Any],
    direct_chain: Dict[str, Any],
) -> Dict[str, float]:
    reg = load_history_probe_registry()
    weights = reg['carryover_channels']
    metrics = observed_metrics
    diag = meta_neural.get('diagnostic_metrics', {}) if meta_neural else {}
    transition_metrics = (transition_entry or {}).get('transition_metrics', {})
    retained_shell_memory = float(metrics.get('shell_stress', 0.0)) * float(weights['retained_shell_memory'])
    latent_remainder_preload = float(metrics.get('latent_remainder_ratio', 0.0)) * float(weights['latent_remainder_preload'])
    anchor_carrier_lag = abs(float(metrics.get('alignment_gap', 0.0))) * float(weights['anchor_carrier_lag'])
    mirror_pool_preload = float(diag.get('mirror_pool_load_ratio', meta_neural.get('mirror_pool_load_ratio', 0.0))) * float(weights['mirror_pool_preload'])
    temporal_drag = max(0.0, 1.0 - float(metrics.get('temporal_continuity', 1.0))) * float(weights['temporal_drag'])
    transfer_drag = float(transition_metrics.get('latent_remainder_ratio', 0.0)) * 0.15
    operator_soft = max(0.0, 0.62 - float(direct_chain.get('operator_binding_ratio', 0.62))) * 0.18
    total = retained_shell_memory + latent_remainder_preload + anchor_carrier_lag + mirror_pool_preload + temporal_drag + transfer_drag + operator_soft
    return {
        'retained_shell_memory': round(retained_shell_memory, 6),
        'latent_remainder_preload': round(latent_remainder_preload, 6),
        'anchor_carrier_lag': round(anchor_carrier_lag, 6),
        'mirror_pool_preload': round(mirror_pool_preload, 6),
        'temporal_drag': round(temporal_drag + transfer_drag, 6),
        'history_state_score': round(_clip01(total), 6),
    }


def _build_history_augmented_metrics(
    base_metrics: Dict[str, float],
    forward_probe: Dict[str, Any],
    history_components: Dict[str, float],
    semantic: Dict[str, Any],
) -> Dict[str, float]:
    replayed = dict(forward_probe.get('replayed_metrics', {}))
    shell_memory = history_components['retained_shell_memory']
    latent = history_components['latent_remainder_preload']
    lag = history_components['anchor_carrier_lag']
    mirror = history_components['mirror_pool_preload']
    temporal_drag = history_components['temporal_drag']
    replayed['shell_stress'] = round(replayed.get('shell_stress', base_metrics.get('shell_stress', 0.0)) + 0.95 * shell_memory + 0.70 * latent + 0.28 * lag + 0.10 * mirror, 6)
    replayed['latent_remainder_ratio'] = round(_clip01(replayed.get('latent_remainder_ratio', base_metrics.get('latent_remainder_ratio', 0.0)) + 0.85 * latent + 0.22 * mirror + 0.12 * shell_memory), 6)
    replayed['information_retention_ratio'] = round(_clip01(replayed.get('information_retention_ratio', base_metrics.get('information_retention_ratio', 1.0)) + 0.10 * mirror - 0.08 * temporal_drag), 6)
    replayed['temporal_continuity'] = round(_clip01(replayed.get('temporal_continuity', base_metrics.get('temporal_continuity', 1.0)) - 0.35 * temporal_drag + 0.10 * mirror), 6)
    replayed['classification_margin'] = round(max(0.0, replayed.get('classification_margin', base_metrics.get('classification_margin', 0.0)) - 0.24 * shell_memory - 0.18 * lag), 6)
    replayed['observability_capture'] = round(_clip01(replayed.get('observability_capture', base_metrics.get('observability_capture', 0.0)) + 0.06 * mirror), 6)
    # preserve translation energy but allow shell stress to dominate when history matters
    replayed['transport_coherence'] = round(_clip01(replayed.get('transport_coherence', base_metrics.get('transport_coherence', 0.0)) - 0.06 * lag), 6)
    return replayed


def build_history_defined_probe(
    stimulus_name: str,
    observed_metrics: Dict[str, float],
    semantic: Dict[str, Any],
    substrate_entry: Dict[str, Any],
    transition_entry: Dict[str, Any] | None,
    meta_neural: Dict[str, Any],
    direct_chain: Dict[str, Any],
    sidecar_probe: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_history_probe_registry()
    forward_probe = sidecar_probe.get('drive_package_probe', {})
    forward_score = float(forward_probe.get('semantic_reactivation_match_score', 0.0))
    target_label = str(semantic.get('semantic_label', 'mixed_transition'))
    history_components = _history_state_score(observed_metrics, semantic, substrate_entry, transition_entry, meta_neural, direct_chain)
    history_required = (
        target_label in set(reg['history_state_candidates'])
        and (
            history_components['history_state_score'] >= float(reg['forward_vs_history']['history_required_floor'])
            or float(observed_metrics.get('shell_stress', 0.0)) >= 0.33
            or float(observed_metrics.get('latent_remainder_ratio', 0.0)) >= 0.18
        )
    )
    history_metrics = _build_history_augmented_metrics(observed_metrics, forward_probe, history_components, semantic)
    replayed_semantic = semantic_projection(history_metrics, 1 if history_required else 0)
    match = 1.0 if replayed_semantic['semantic_label'] == target_label else 0.0
    history_score = _clip01(
        0.72 * match
        + 0.12 * max(0.0, 1.0 - abs(float(replayed_semantic.get('classification_margin', 0.0)) - float(semantic.get('classification_margin', 0.0))))
        + 0.16 * history_components['history_state_score']
    )
    improvement = round(history_score - forward_score, 6)
    suspected = bool(
        history_required
        or improvement >= float(reg['forward_vs_history']['history_improvement_floor'])
        or (
            target_label in set(reg['history_state_candidates'])
            and forward_score < float(reg['forward_vs_history']['history_match_floor'])
        )
    )
    standard_review = {
        'current_standard': reg['semantic_standard_review']['current_standard'],
        'candidate_standard': reg['semantic_standard_review']['candidate_standard'],
        'status': reg['semantic_standard_review']['status'],
        'review_reason': 'history-aware replay changes the result' if suspected else 'current standard still adequate for this case',
        'automatic_redefinition_allowed': False,
    }
    return {
        'version': reg['version'],
        'stimulus_name': stimulus_name,
        'target_semantic_label': target_label,
        'forward_replay': {
            'matched': bool(forward_probe.get('matched', False)),
            'semantic_reactivation_match_score': round(forward_score, 6),
            'replayed_semantic_label': str(forward_probe.get('replayed_semantic', {}).get('semantic_label', 'unknown')),
        },
        'history_components': history_components,
        'history_required': history_required,
        'history_replay': {
            'replayed_metrics': history_metrics,
            'replayed_semantic': replayed_semantic,
            'semantic_reactivation_match_score': round(history_score, 6),
            'matched': history_score >= float(reg['forward_vs_history']['history_match_floor']),
        },
        'history_dependence_improvement': improvement,
        'history_dependence_suspected': suspected,
        'semantic_standard_review': standard_review,
        'simple_summary': reg['simple_summary'],
    }
