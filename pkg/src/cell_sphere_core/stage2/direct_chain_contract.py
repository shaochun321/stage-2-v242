from __future__ import annotations
from typing import Any, Dict, List
from .registries import load_direct_chain_registry

def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))

def build_direct_chain_contract(metrics: Dict[str, float], cells: Dict[str, Any], meta_neural: Dict[str, Any], info_chain: Dict[str, Any], material_operator: Dict[str, Any], governance: Dict[str, Any]) -> Dict[str, Any]:
    reg = load_direct_chain_registry(); contract = reg['chain_contract']; route=list(contract['route'])
    route_present = all(name in cells for name in route)
    source_values = {
        'strain': float(metrics.get('translation_strength', 0.0)),
        'interface_flux': float(metrics.get('transport_coherence', 0.0)),
        'carrier_density': float(metrics.get('translation_strength', 0.0)),
        'anchor_potential': float(metrics.get('observability_capture', 0.0)),
        'shell0_bias': float(metrics.get('shell_stress', 0.0)),
    }
    target = float(meta_neural.get('unit_information_target', {}).get('effective_target', 1.0)) or 1.0
    allocs = material_operator.get('allocations', {})
    coverage_hits = 0; binding_ratios=[]; state_correspondence: List[Dict[str, Any]]=[]
    for spec in contract['state_correspondence_required']:
        region=spec['stage2_region']; signal=(cells.get(region) or {}).get('signal', {})
        key = spec['stage1_channel']; carrier_value = float(signal.get(key, 0.0))
        if key == 'shell0_bias': carrier_value = float(signal.get('shell0_bias', 0.0))
        alloc = float(allocs.get(spec['operator'], {}).get('assigned_load', 0.0)); binding_ratio=_clip01(alloc/max(target,1e-6)); binding_ratios.append(binding_ratio)
        bound = carrier_value > 0.0 and binding_ratio >= 0.10
        if bound: coverage_hits += 1
        state_correspondence.append({'stage1_channel':key,'stage2_region':region,'operator':spec['operator'],'state_role':spec['state_role'],'source_value':round(source_values.get(key,0.0),6),'carrier_value':round(carrier_value,6),'binding_ratio':round(binding_ratio,6),'bound':bound,'note':'State is carried forward only as governed carrier state.'})
    correspondence_coverage = _clip01(coverage_hits/max(len(state_correspondence),1))
    operator_binding_ratio = round(sum(binding_ratios)/max(len(binding_ratios),1),6)
    chain_alignment_score = _clip01(0.34*float(info_chain.get('alignment_score',0.0)) + 0.28*float(material_operator.get('operator_alignment_score',0.0)) + 0.22*correspondence_coverage + 0.16*(1.0 if route_present else 0.0))
    blockers=[]
    if not route_present: blockers.append('route_missing')
    if correspondence_coverage < float(contract['minimum_correspondence_coverage']): blockers.append('state_correspondence_insufficient')
    if operator_binding_ratio < float(contract['minimum_binding_ratio']): blockers.append('operator_underbinding')
    if chain_alignment_score < float(contract['minimum_chain_alignment_for_bounded_progress']): blockers.append('chain_alignment_below_floor')
    if governance.get('promotion_allowed', False) is False: blockers.append('reader_audit_not_cleared')
    status='chain-bound'
    if blockers: status='chain-soft'
    if (not route_present) or correspondence_coverage < 0.40: status='chain-gap'
    return {'version':reg['version'],'route':route,'route_present':route_present,'semantic_authority':contract['semantic_authority'],'direct_semantic_promotion_allowed':bool(contract['direct_semantic_promotion_allowed']),'state_correspondence':state_correspondence,'correspondence_coverage':round(correspondence_coverage,6),'operator_binding_ratio':operator_binding_ratio,'chain_alignment_score':round(chain_alignment_score,6),'status':status,'blockers':blockers,'simple_summary':contract['simple_summary']}
