from __future__ import annotations
from copy import deepcopy
from typing import Any, Dict, List
from .meta_neural_system import build_meta_neural_system
from .registries import load_sidecar_probe_registry
from .semantic_drive_package import build_forward_matched_drive_package, replay_drive_package
from .semantic_inversion import semantic_projection

def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))

def _expected_behavior(label: str, reg: Dict[str, Any]) -> str:
    return str(reg['behavior_probe']['expected_behavior_map'].get(label, 'uncertain_hold'))

def _predict_behavior_from_drive_package(package: Dict[str, Any], expected_behavior: str) -> Dict[str, Any]:
    signal = package['physical_signal']
    translation_energy = float(signal.get('strain', 0.0)) + 0.9 * float(signal.get('carrier_density', 0.0)) + 0.8 * float(signal.get('interface_flux', 0.0))
    shell_bias = float(signal.get('shell0_bias', 0.0)); anchor = float(signal.get('anchor_potential', 0.0))
    if translation_energy >= 0.52 and shell_bias < 0.12: predicted = 'translation_drive'
    elif translation_energy >= 0.46 and shell_bias >= 0.12: predicted = 'translation_shell_guarded'
    elif anchor >= 0.08 or package['signal_budget_total'] < 0.18: predicted = 'static_hold'
    else: predicted = 'uncertain_hold'
    match_bonus = 1.0 if predicted == expected_behavior else 0.0
    mismatch = abs(translation_energy - float(package['signal_budget_total']))
    match_score = _clip01(0.62 * match_bonus + 0.24 * max(0.0, 1.0 - mismatch) + 0.14 * max(0.0, 1.0 - shell_bias))
    return {'expected_behavior': expected_behavior, 'predicted_behavior': predicted, 'semantic_behavior_match_score': round(match_score, 6), 'matched': match_score >= 0.72}

def _apply_mask(metrics: Dict[str, float], scheme: Dict[str, Any]) -> Dict[str, float]:
    masked = deepcopy(metrics); channel = str(scheme['channel']); mode = str(scheme.get('mode', 'scale')); value = float(scheme.get('value', 0.0))
    if mode == 'scale': masked[channel] = round(float(masked.get(channel, 0.0)) * value, 6)
    elif mode == 'set': masked[channel] = round(value, 6)
    else: masked[channel] = round(float(masked.get(channel, 0.0)), 6)
    if channel == 'transport_coherence': masked['classification_margin'] = round(max(0.0, float(masked.get('classification_margin', 0.0)) - 0.05), 6)
    if channel == 'observability_capture': masked['classification_margin'] = round(max(0.0, float(masked.get('classification_margin', 0.0)) - 0.03), 6)
    if channel == 'translation_strength': masked['classification_margin'] = round(max(0.0, float(masked.get('classification_margin', 0.0)) - 0.06), 6)
    return masked

def build_sidecar_probe(stimulus_name: str, metrics: Dict[str, float], semantic: Dict[str, Any], governance: Dict[str, Any], info_chain: Dict[str, Any], material_operator: Dict[str, Any], meta_neural: Dict[str, Any], substrate_entry: Dict[str, Any], direct_chain: Dict[str, Any]) -> Dict[str, Any]:
    reg = load_sidecar_probe_registry(); expected = _expected_behavior(str(semantic.get('semantic_label', 'mixed_transition')), reg)
    drive_package = build_forward_matched_drive_package(semantic, governance, direct_chain, material_operator)
    replay = replay_drive_package(drive_package)
    behavior = _predict_behavior_from_drive_package(drive_package, expected)
    masking_rows: List[Dict[str, Any]] = []; fragility = 0.0
    for scheme in reg['masking_probe']['schemes']:
        masked_metrics = _apply_mask(metrics, scheme)
        masked_semantic = semantic_projection(masked_metrics, 0)
        masked_meta = build_meta_neural_system(masked_metrics, substrate_entry, recursive_depth=int(meta_neural.get('recursive_depth', 3)), replication=int(meta_neural.get('replication', 2)))
        semantic_shift = 0.0 if masked_semantic['semantic_label'] == semantic.get('semantic_label') else 0.25
        capacity_shift = abs(float(masked_meta.get('capacity_margin', 0.0)) - float(meta_neural.get('capacity_margin', 0.0)))
        mirror_shift = abs(float(masked_meta.get('mirror_pool_load_ratio', 0.0)) - float(meta_neural.get('mirror_pool_load_ratio', 0.0)))
        change_score = _clip01(semantic_shift + 0.35 * min(1.0, capacity_shift) + 0.40 * mirror_shift); fragility = max(fragility, change_score)
        masking_rows.append({'scheme_id': scheme['id'],'label': scheme['label'],'masked_channel': scheme['channel'],'activated_state': {'semantic_label_proxy': masked_semantic['semantic_label'],'meta_neural_projection': masked_meta['meta_neural_projection'],'capacity_margin': round(float(masked_meta['capacity_margin']), 6),'mirror_pool_load_ratio': round(float(masked_meta['mirror_pool_load_ratio']), 6)},'change_score': round(change_score, 6)})
    isolation_contract = deepcopy(reg['isolation_contract']); isolation_risk = 0.0 if isolation_contract['sandbox_only'] and isolation_contract['mainline_mutation_allowed'] is False else 1.0
    return {'version': reg['version'],'module_role': isolation_contract['module_role'],'isolation_contract': isolation_contract,'drive_package_probe': {'package': drive_package, **replay},'behavior_probe': behavior,'masking_probe': {'mode': reg['masking_probe']['mode'],'schemes': masking_rows,'fragility_score': round(fragility, 6),'fragile': fragility >= float(reg['masking_probe']['fragility_floor'])},'governance': {'semantic_authority': 'reader_audit_external_only','stage1_autonomy_allowed': False,'stage2_autonomy_allowed': False,'sidecar_isolation_risk': round(isolation_risk, 6),'mainline_mutation_allowed': False},'simple_summary': '用与正向过程同型的受限数值驱动包，在隔离沙箱里从底层重放，验证 Stage-2 能否重新激活成选取的类语义，并辅以遮蔽实验。','stimulus_name': stimulus_name,'design_note': 'Current Stage-1 forcing model is matched to forward inertial families rather than random traction-point fields.'}
