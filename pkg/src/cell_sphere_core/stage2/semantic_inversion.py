from __future__ import annotations

from typing import Any, Dict

from .types import PhysicalSignal


def build_observed_metrics(
    cells: Dict[str, dict],
    stimulus: PhysicalSignal,
    substrate_overrides: Dict[str, float] | None = None,
) -> Dict[str, float]:
    s0 = cells['s0']['signal']
    o0 = cells['o0']['signal']
    p0 = cells['p0']['signal']
    r0 = cells['r0']['signal']
    b0 = cells['b0']['signal']
    translation_strength = 0.55 * float(p0['carrier_density']) + 0.45 * float(b0['interface_flux'])
    static_strength = 0.6 * float(s0['strain']) + 0.4 * float(o0['anchor_potential'])
    alignment_gap = abs(float(o0['anchor_potential']) - float(p0['carrier_density']))
    residual_excess = max(0.0, float(r0['residual_load']) - 0.28)
    shell_stress = float(stimulus.shell0_bias) + 0.8 * residual_excess
    transport_coherence = max(0.0, 1.0 - abs(float(b0['interface_flux']) - float(p0['carrier_density'])))
    classification_margin = max(0.0, translation_strength - 0.35 * shell_stress - 0.25 * alignment_gap)
    metrics = {
        'translation_strength': round(translation_strength, 6),
        'static_strength': round(static_strength, 6),
        'alignment_gap': round(alignment_gap, 6),
        'residual_excess': round(residual_excess, 6),
        'shell_stress': round(shell_stress, 6),
        'transport_coherence': round(transport_coherence, 6),
        'classification_margin': round(classification_margin, 6),
    }
    if substrate_overrides:
        for key, value in substrate_overrides.items():
            metrics[key] = round(float(value), 6)
    return metrics


def semantic_projection(metrics: Dict[str, float], ledger_event_count: int) -> Dict[str, Any]:
    translation_strength = metrics['translation_strength']
    static_strength = metrics['static_strength']
    shell_stress = metrics['shell_stress']
    margin = metrics['classification_margin']
    transport = metrics['transport_coherence']
    temporal_continuity = metrics.get('temporal_continuity', 1.0)
    observability = metrics.get('observability_capture', 0.0)
    retention = metrics.get('information_retention_ratio', 1.0)
    latent_remainder = metrics.get('latent_remainder_ratio', 0.0)

    if translation_strength < 0.18 and static_strength < 0.18:
        label = 'static_like'
    elif shell_stress >= 0.33 or ledger_event_count > 0:
        label = 'translation_like_shell_stressed'
    elif margin >= 0.12 and (
        transport >= 0.74
        or translation_strength >= 0.45
        or (translation_strength >= 0.4 and shell_stress < 0.18 and margin >= 0.18)
    ):
        label = 'translation_like'
    else:
        label = 'mixed_transition'
    confidence = max(
        0.0,
        min(
            0.99,
            0.43
            + 0.68 * margin
            + 0.12 * transport
            + 0.06 * temporal_continuity
            + 0.05 * observability
            + 0.05 * retention
            - 0.12 * latent_remainder
            - 0.18 * shell_stress,
        ),
    )
    shell_label = 'shell-critical' if shell_stress >= 0.5 else 'shell-stressed' if shell_stress >= 0.28 else 'shell-stable'
    transport_label = 'coherent' if transport >= 0.8 else 'softening' if transport >= 0.62 else 'fragmented'
    substrate_sampling = 'dense-sampled' if retention >= 0.78 and latent_remainder <= 0.18 else 'partial-sampled' if retention >= 0.56 else 'sparse-sampled'
    return {
        'semantic_label': label,
        'semantic_confidence': round(confidence, 6),
        'shell_projection': shell_label,
        'transport_projection': transport_label,
        'classification_margin': margin,
        'temporal_continuity': round(float(temporal_continuity), 6),
        'observability_capture': round(float(observability), 6),
        'information_retention_ratio': round(float(retention), 6),
        'latent_remainder_ratio': round(float(latent_remainder), 6),
        'substrate_sampling_projection': substrate_sampling,
    }
