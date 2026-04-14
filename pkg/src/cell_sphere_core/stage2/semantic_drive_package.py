from __future__ import annotations
from dataclasses import asdict
from typing import Any, Dict
from .registries import load_sidecar_probe_registry
from .semantic_inversion import semantic_projection
from .types import PhysicalSignal

def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))

def build_forward_matched_drive_package(semantic: Dict[str, Any], governance: Dict[str, Any], direct_chain: Dict[str, Any], material_operator: Dict[str, Any]) -> Dict[str, Any]:
    full_reg = load_sidecar_probe_registry()
    reg = full_reg['drive_package']
    label = str(semantic.get('semantic_label', 'mixed_transition'))
    template = reg['semantic_templates'].get(label, reg['semantic_templates']['mixed_transition'])
    confidence = float(governance.get('governed_semantic_projection', {}).get('semantic_confidence', semantic.get('semantic_confidence', 0.0)))
    operator_alignment = float(material_operator.get('operator_alignment_score', 0.0))
    chain_alignment = float(direct_chain.get('chain_alignment_score', 0.0))
    gain = _clip01(0.45 * confidence + 0.30 * operator_alignment + 0.25 * chain_alignment)
    gain = max(gain, 0.18)
    source_values = {row['stage1_channel']: float(row.get('source_value', 0.0)) for row in direct_chain.get('state_correspondence', [])}
    binding_values = {row['stage1_channel']: float(row.get('binding_ratio', 0.0)) for row in direct_chain.get('state_correspondence', [])}
    max_channel = float(reg['max_channel_signal']); max_total = float(reg['max_total_signal'])
    signal_values = {}; total = 0.0
    for key, base in template['signal_template'].items():
        source = float(source_values.get(key, 0.0)); binding = float(binding_values.get(key, 0.0))
        matched = 0.65 * float(base) + 0.35 * (source * max(binding, 0.18))
        value = min(max_channel, matched * gain)
        signal_values[key] = round(value, 6); total += value
    if total > max_total and total > 0.0:
        scale = max_total / total
        signal_values = {k: round(v * scale, 6) for k, v in signal_values.items()}; total = max_total
    signal = PhysicalSignal(strain=float(signal_values.get('strain', 0.0)), interface_flux=float(signal_values.get('interface_flux', 0.0)), carrier_density=float(signal_values.get('carrier_density', 0.0)), anchor_potential=float(signal_values.get('anchor_potential', 0.0)), residual_load=0.0, shell0_bias=float(signal_values.get('shell0_bias', 0.0)))
    return {'version':full_reg['version'],'selected_semantic_label':label,'drive_family':template['drive_family'],'base_gain':round(gain,6),'bounded':True,'physical_signal':asdict(signal),'signal_budget_total':round(total,6),'simple_summary':reg['simple_summary'],'note':'Drive package matches the forward physical family instead of using random traction points.'}

def replay_drive_package(package: Dict[str, Any]) -> Dict[str, Any]:
    signal = package['physical_signal']
    strain = float(signal.get('strain', 0.0)); interface_flux = float(signal.get('interface_flux', 0.0)); carrier = float(signal.get('carrier_density', 0.0)); anchor = float(signal.get('anchor_potential', 0.0)); shell0_bias = float(signal.get('shell0_bias', 0.0))
    translation_strength = 0.58 * strain + 0.42 * carrier + 0.28 * interface_flux
    static_strength = 0.52 * anchor + 0.22 * strain
    alignment_gap = abs(anchor - carrier)
    shell_stress = shell0_bias + max(0.0, anchor - 0.22) * 0.40
    transport = max(0.0, 1.0 - abs(interface_flux - carrier))
    observability = _clip01(0.64 * anchor + 0.18 * interface_flux + 0.14 * strain)
    temporal = _clip01(0.76 + 0.10 * transport - 0.08 * shell_stress)
    retention = _clip01(0.62 + 0.20 * transport + 0.10 * strain - 0.16 * shell_stress)
    latent = _clip01(0.12 + 0.30 * shell_stress + 0.18 * alignment_gap)
    classification_margin = max(0.0, translation_strength - 0.35 * shell_stress - 0.25 * alignment_gap)
    metrics = {'translation_strength':round(translation_strength,6),'static_strength':round(static_strength,6),'alignment_gap':round(alignment_gap,6),'residual_excess':round(max(0.0, shell_stress - 0.30),6),'shell_stress':round(shell_stress,6),'transport_coherence':round(transport,6),'classification_margin':round(classification_margin,6),'observability_capture':round(observability,6),'temporal_continuity':round(temporal,6),'information_retention_ratio':round(retention,6),'latent_remainder_ratio':round(latent,6)}
    semantic = semantic_projection(metrics, 0)
    expected = str(package['selected_semantic_label'])
    mismatch = 0.0 if semantic['semantic_label'] == expected else 0.35
    match_score = _clip01(0.68 * (1.0 if semantic['semantic_label'] == expected else 0.0) + 0.18 * max(0.0, 1.0 - abs(metrics['classification_margin'] - float(semantic['classification_margin']))) + 0.14 * max(0.0, 1.0 - mismatch))
    return {'replayed_metrics':metrics,'replayed_semantic':semantic,'semantic_reactivation_match_score':round(match_score,6),'matched':match_score >= float(load_sidecar_probe_registry()['drive_package']['reactivation_match_floor'])}
