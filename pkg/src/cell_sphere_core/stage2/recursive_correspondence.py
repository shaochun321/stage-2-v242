from __future__ import annotations

from typing import Any, Dict, List


def state_information_mass(metrics: Dict[str, float], ledger_event_count: int, semantic_confidence: float) -> float:
    weighted = (
        0.9 * float(metrics['translation_strength'])
        + 0.5 * float(metrics['static_strength'])
        + 0.7 * float(metrics['transport_coherence'])
        + 0.8 * float(metrics['classification_margin'])
        + 0.6 * float(metrics['shell_stress'])
        + 0.3 * float(metrics['alignment_gap'])
        + 0.2 * float(metrics['residual_excess'])
        + 0.2 * float(metrics.get('temporal_continuity', 1.0))
        + 0.15 * float(metrics.get('information_retention_ratio', 1.0))
        - 0.08 * float(metrics.get('latent_remainder_ratio', 0.0))
        + 0.2 * float(semantic_confidence)
        + 0.05 * float(ledger_event_count)
    )
    return round(weighted, 6)


def build_timeline_entry(
    step_index: int,
    metrics: Dict[str, float],
    semantic: Dict[str, Any],
    queue: List[Dict[str, Any]],
    ledger_event_count: int,
) -> Dict[str, Any]:
    info_mass = state_information_mass(metrics, ledger_event_count, float(semantic['semantic_confidence']))
    return {
        'step_index': step_index,
        'metrics': metrics,
        'semantic_projection': semantic,
        'queue_head': queue[:4],
        'ledger_event_count': ledger_event_count,
        'state_information_mass': info_mass,
    }


def _substrate_node(step: int, entry: Dict[str, Any]) -> Dict[str, Any]:
    strata = entry['interface_bundle_discrete_strata']
    return {
        'node_id': f'T@t{step}',
        'axis': 'T_k',
        'step_index': step,
        'registry_ref': ['T001', 'T002', 'T003', 'T004', 'T005'],
        'state_information_mass': entry['state_information_mass'],
        'state_channels': {
            'measurement_capture': strata['measurement']['capture_strength'],
            'coupling_capture': strata['coupling']['capture_strength'],
            'observability_capture': strata['observability']['capture_strength'],
            'temporal_continuity': entry['temporal_continuity'],
            'substrate_record_gap': entry['substrate_record_gap'],
        },
        'note': 'substrate trace node retains the hidden physical spacetime record through interface-bundle discrete strata; formal layers above T_k remain frozen in v202',
    }


def _origin_node(step: int, entry: Dict[str, Any]) -> Dict[str, Any]:
    metrics = entry['metrics']
    return {
        'node_id': f'O@t{step}',
        'axis': 'O_k',
        'step_index': step,
        'registry_ref': ['O001', 'O002', 'O003', 'O004', 'O007'],
        'state_information_mass': entry['state_information_mass'],
        'state_channels': {
            'translation_strength': metrics['translation_strength'],
            'static_strength': metrics['static_strength'],
            'transport_coherence': metrics['transport_coherence'],
            'shell_stress': metrics['shell_stress'],
            'classification_margin': metrics['classification_margin'],
            'measurement_capture': metrics.get('measurement_capture', 0.0),
            'information_retention_ratio': metrics.get('information_retention_ratio', 1.0),
        },
        'note': 'retained full-state snapshot before semantic inversion and residual extraction',
    }


def _semantic_node(step: int, entry: Dict[str, Any]) -> Dict[str, Any]:
    semantic = entry['semantic_projection']
    return {
        'node_id': f'P@t{step}',
        'axis': 'P_k',
        'step_index': step,
        'registry_ref': ['P001', 'P002', 'P003', 'P004'],
        'state_information_mass': round(0.88 * entry['state_information_mass'], 6),
        'state_channels': {
            'semantic_label': semantic['semantic_label'],
            'semantic_confidence': semantic['semantic_confidence'],
            'shell_projection': semantic['shell_projection'],
            'transport_projection': semantic['transport_projection'],
            'substrate_sampling_projection': semantic.get('substrate_sampling_projection', 'partial-sampled'),
            'classification_margin': semantic['classification_margin'],
            'temporal_continuity': semantic.get('temporal_continuity', 1.0),
        },
        'note': 'semantic inversion compresses origin-state into recognizer-facing meaning',
    }


def _residual_node(step: int, entry: Dict[str, Any]) -> Dict[str, Any]:
    queue_head = entry['queue_head']
    top = queue_head[0] if queue_head else {'residual_id': 'R000', 'name': 'none', 'priority': 0.0}
    return {
        'node_id': f'R@t{step}',
        'axis': 'R_k',
        'step_index': step,
        'registry_ref': [row['residual_id'] for row in queue_head] or ['R000'],
        'state_information_mass': round(0.72 * entry['state_information_mass'], 6),
        'state_channels': {
            'top_residual_id': top['residual_id'],
            'top_residual_name': top['name'],
            'top_priority': top['priority'],
            'queue_size': len(queue_head),
        },
        'note': 'residual bundle captures the unexplained remainder after semantic inversion',
    }


def _emergent_origin_node(step: int, entry: Dict[str, Any], source_residual_id: str) -> Dict[str, Any]:
    metrics = entry['metrics']
    return {
        'node_id': f'O_shell0@t{step}',
        'axis': 'O_k',
        'step_index': step,
        'registry_ref': ['O006'],
        'state_information_mass': round(0.64 * entry['state_information_mass'], 6),
        'state_channels': {
            'shell_stress': metrics['shell_stress'],
            'transport_coherence': metrics['transport_coherence'],
            'state_information_mass': entry['state_information_mass'],
            'source_residual_id': source_residual_id,
        },
        'note': 'recursive reinstantiation of shell0-facing interface state into next spacetime slice',
    }


def _edge(
    edge_id: str,
    source: str,
    target: str,
    source_step: int,
    target_step: int,
    transform_type: str,
    carried_channels: List[str],
    carried_information_mass: float,
    note: str,
    extras: Dict[str, Any] | None = None,
) -> Dict[str, Any]:
    row = {
        'edge_id': edge_id,
        'source': source,
        'target': target,
        'source_step': source_step,
        'target_step': target_step,
        'transform_type': transform_type,
        'carried_state_channels': carried_channels,
        'carried_information_mass': round(carried_information_mass, 6),
        'note': note,
    }
    if extras:
        row.update(extras)
    return row


def build_recursive_correspondence_trace(
    timeline: List[Dict[str, Any]],
    substrate_timeline: List[Dict[str, Any]],
    substrate_transition_trace: List[Dict[str, Any]] | None = None,
) -> Dict[str, Any]:
    nodes: List[Dict[str, Any]] = []
    edges: List[Dict[str, Any]] = []
    transition_by_step = {int(t['step_pair'][1]): t for t in (substrate_transition_trace or [])}
    for entry, substrate_entry in zip(timeline, substrate_timeline):
        step = int(entry['step_index'])
        t_node = _substrate_node(step, substrate_entry)
        o_node = _origin_node(step, entry)
        p_node = _semantic_node(step, entry)
        r_node = _residual_node(step, entry)
        nodes.extend([t_node, o_node, p_node, r_node])
        edges.append(
            _edge(
                edge_id=f'E_TO_t{step}',
                source=t_node['node_id'],
                target=o_node['node_id'],
                source_step=step,
                target_step=step,
                transform_type='substrate_to_origin_sampling',
                carried_channels=['measurement_capture', 'coupling_capture', 'observability_capture'],
                carried_information_mass=0.93 * substrate_entry['state_information_mass'],
                note='same-slice interface-bundle discrete strata sample the hidden substrate trace into origin-visible state',
            )
        )
        edges.append(
            _edge(
                edge_id=f'E_OP_t{step}',
                source=o_node['node_id'],
                target=p_node['node_id'],
                source_step=step,
                target_step=step,
                transform_type='origin_to_semantic_inversion',
                carried_channels=['translation_strength', 'static_strength', 'transport_coherence', 'shell_stress'],
                carried_information_mass=0.88 * entry['state_information_mass'],
                note='strict same-slice inversion from retained origin-state into semantic recognizer state',
            )
        )
        edges.append(
            _edge(
                edge_id=f'E_PR_t{step}',
                source=p_node['node_id'],
                target=r_node['node_id'],
                source_step=step,
                target_step=step,
                transform_type='semantic_to_residual_extraction',
                carried_channels=['semantic_label', 'classification_margin', 'top_residual_priority'],
                carried_information_mass=0.72 * entry['state_information_mass'],
                note='strict same-slice extraction of unresolved divergence after semantic recognition',
            )
        )
        if step in transition_by_step:
            transition = transition_by_step[step]
            edges.append(
                _edge(
                    edge_id=f'E_TT_t{step-1}_to_t{step}',
                    source=f'T@t{step-1}',
                    target=t_node['node_id'],
                    source_step=step - 1,
                    target_step=step,
                    transform_type='substrate_slice_transfer',
                    carried_channels=['measurement', 'coupling', 'observability', 'temporal_continuity'],
                    carried_information_mass=transition['conserved_information_mass'],
                    note='strict cross-slice transfer accounting from one substrate slice to the next without loop closure; T_k deepening remains exception-only',
                    extras={
                        'conserved_information_mass': transition['conserved_information_mass'],
                        'dissipated_information_mass': transition['dissipated_information_mass'],
                        'reintroduced_information_mass': transition['reintroduced_information_mass'],
                        'information_retention_ratio': transition['information_retention_ratio'],
                        'latent_remainder_ratio': transition['latent_remainder_ratio'],
                        'dominant_transition_mode': transition['dominant_transition_mode'],
                    },
                )
            )
        if step < len(timeline) - 1:
            next_entry = timeline[step + 1]
            top = entry['queue_head'][0] if entry['queue_head'] else {'residual_id': 'R000', 'priority': 0.0, 'name': 'none'}
            next_t_node = f'T@t{step + 1}'
            next_o_node = f'O@t{step + 1}'
            edges.append(
                _edge(
                    edge_id=f'E_RT_t{step}_to_t{step+1}',
                    source=r_node['node_id'],
                    target=next_t_node,
                    source_step=step,
                    target_step=step + 1,
                    transform_type='residual_to_substrate_reinstantiation',
                    carried_channels=['top_residual_id', 'top_priority', 'shell_stress', 'transport_coherence'],
                    carried_information_mass=0.44 * entry['state_information_mass'],
                    note='residual remainder changes the next substrate slice before any origin-visible sampling happens',
                )
            )
            edges.append(
                _edge(
                    edge_id=f'E_RO_t{step}_to_t{step+1}',
                    source=r_node['node_id'],
                    target=next_o_node,
                    source_step=step,
                    target_step=step + 1,
                    transform_type='residual_to_origin_reinstantiation',
                    carried_channels=['top_residual_id', 'top_priority', 'shell_stress', 'transport_coherence'],
                    carried_information_mass=0.41 * entry['state_information_mass'],
                    note='strict next-slice transfer: residual remainder alters the next origin-state without closing a loop',
                )
            )
            if (
                entry['metrics']['shell_stress'] >= 0.28
                or top['residual_id'] in {'R003', 'R005'}
                or next_entry['metrics']['shell_stress'] >= 0.28
            ):
                emergent = _emergent_origin_node(step + 1, next_entry, top['residual_id'])
                nodes.append(emergent)
                edges.append(
                    _edge(
                        edge_id=f'E_R_shell_t{step}_to_t{step+1}',
                        source=r_node['node_id'],
                        target=emergent['node_id'],
                        source_step=step,
                        target_step=step + 1,
                        transform_type='residual_to_emergent_origin',
                        carried_channels=['shell_stress', 'transport_coherence', 'top_residual_id'],
                        carried_information_mass=0.37 * entry['state_information_mass'],
                        note='shell-like residual pressure is not closed; it reappears as an origin-side interface state in the next slice',
                    )
                )
                edges.append(
                    _edge(
                        edge_id=f'E_Oshell_P_t{step+1}',
                        source=emergent['node_id'],
                        target=f'P@t{step+1}',
                        source_step=step + 1,
                        target_step=step + 1,
                        transform_type='emergent_origin_to_semantic_projection',
                        carried_channels=['shell_stress', 'state_information_mass'],
                        carried_information_mass=0.29 * next_entry['state_information_mass'],
                        note='the emergent shell-facing origin-state becomes available to semantic projection in the new slice',
                    )
                )

    return {
        'version': 'v201',
        'node_count': len(nodes),
        'edge_count': len(edges),
        'is_closed_loop': False,
        'correspondence_principle': 'recursive spacetime transfer without loop closure; T_k, O_k, P_k, and R_k may convert across successive slices with explicit state information mass and strict transfer accounting',
        'nodes': nodes,
        'edges': edges,
    }
