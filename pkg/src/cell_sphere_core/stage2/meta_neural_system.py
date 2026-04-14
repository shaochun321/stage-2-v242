from __future__ import annotations

from collections import defaultdict
from copy import deepcopy
from typing import Any, Dict, List, Tuple


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def _build_input_pulses(metrics: Dict[str, float], substrate_entry: Dict[str, Any]) -> Dict[str, float]:
    bottom = substrate_entry['physical_bottom']
    return {
        'substrate': round(0.42 * bottom['force_density'] + 0.18 * bottom['compression'], 6),
        'observability': round(0.55 * metrics.get('observability_capture', 0.0) + 0.15 * metrics.get('classification_margin', 0.0), 6),
        'relay': round(0.48 * metrics.get('translation_strength', 0.0) + 0.22 * metrics.get('transport_coherence', 0.0), 6),
        'residual': round(0.38 * metrics.get('residual_excess', 0.0) + 0.30 * metrics.get('shell_stress', 0.0), 6),
        'bridge': round(0.36 * bottom['radial_motion'] + 0.24 * metrics.get('transport_coherence', 0.0), 6),
    }


def _target_information_load(metrics: Dict[str, float], substrate_entry: Dict[str, Any]) -> Dict[str, float]:
    tk_unit = float(substrate_entry.get('state_information_mass', metrics.get('substrate_state_information_mass', 0.0)))
    ok_unit = max(
        float(metrics.get('translation_strength', 0.0)) + 0.5 * float(metrics.get('transport_coherence', 0.0)),
        float(metrics.get('classification_margin', 0.0)) + 0.35 * float(metrics.get('observability_capture', 0.0)),
        0.85 * float(metrics.get('substrate_state_information_mass', 0.0)),
    )
    target = max(tk_unit, ok_unit)
    return {
        't_k_unit_information': round(tk_unit, 6),
        'o_k_unit_information': round(ok_unit, 6),
        'effective_target': round(target, 6),
    }


def _make_cell(name: str, layer_index: int, role: str, base_threshold: float) -> Dict[str, Any]:
    self_weight = round(0.18 + 0.05 * layer_index, 6)
    return {
        'name': name,
        'layer_index': layer_index,
        'role': role,
        'polarity': 'none',
        'memristive_enabled': False,
        'threshold': round(base_threshold + 0.01 * layer_index, 6),
        'leak_rate': round(0.10 + 0.01 * layer_index, 6),
        'inductive_coupling': round(0.54 - 0.03 * layer_index, 6),
        'self_weight': self_weight,
        'refractory_steps': 1,
        'membrane_load': 0.0,
        'inductive_load': 0.0,
        'mirror_pool': 0.0,
        'refractory_timer': 0,
        'last_emitted_pulse': 0.0,
        'unit_capacity': round(0.42 + 0.08 * self_weight + 0.04 * (role in {'relay', 'bridge'}), 6),
        'incoming_last': 0.0,
        'spike_count': 0,
    }


def _build_network(recursive_depth: int, replication: int) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    roles = ['substrate', 'observability', 'relay', 'residual', 'bridge']
    cells: List[Dict[str, Any]] = []
    links: List[Dict[str, Any]] = []
    for layer_index in range(recursive_depth):
        for copy_index in range(replication):
            prefix = f'L{layer_index}R{copy_index}'
            layer_names = {}
            for role in roles:
                name = f'{prefix}_{role}'
                layer_names[role] = name
                cells.append(_make_cell(name=name, layer_index=layer_index, role=role, base_threshold=0.26))
            ring = [
                ('substrate', 'observability', 0.88, 1),
                ('observability', 'relay', 0.92, 1),
                ('relay', 'residual', 0.84, 1),
                ('residual', 'bridge', 0.74, 1),
                ('bridge', 'substrate', 0.58, 2),
            ]
            for source_role, target_role, weight, delay in ring:
                links.append({
                    'source': layer_names[source_role],
                    'target': layer_names[target_role],
                    'weight': weight,
                    'delay': delay,
                    'attenuation': 0.08,
                    'plasticity': 'static',
                })
            if layer_index < recursive_depth - 1:
                next_prefix = f'L{layer_index + 1}R{copy_index}'
                links.extend([
                    {'source': layer_names['bridge'], 'target': f'{next_prefix}_substrate', 'weight': 0.68, 'delay': 2, 'attenuation': 0.10, 'plasticity': 'static'},
                    {'source': layer_names['relay'], 'target': f'{next_prefix}_observability', 'weight': 0.62, 'delay': 2, 'attenuation': 0.08, 'plasticity': 'static'},
                ])
    return cells, links


def build_meta_neural_system(
    metrics: Dict[str, float],
    substrate_entry: Dict[str, Any],
    *,
    recursive_depth: int = 3,
    replication: int = 2,
    cycles: int = 5,
) -> Dict[str, Any]:
    targets = _target_information_load(metrics, substrate_entry)
    cells, links = _build_network(recursive_depth=recursive_depth, replication=replication)
    cell_map = {cell['name']: cell for cell in cells}
    incoming_queues: Dict[str, Dict[int, float]] = defaultdict(dict)
    input_pulses = _build_input_pulses(metrics, substrate_entry)

    matrix = {
        'field_charge': 0.0,
        'diffusion_pool': 0.0,
        'damping': 0.14,
        'support_gain': 0.18,
        'mirror_field_pool': 0.0,
        'carry_pool': 0.0,
    }
    layer_history: List[Dict[str, Any]] = []

    for cycle_index in range(cycles):
        next_schedules: List[Tuple[str, int, float]] = []
        role_emissions: Dict[int, Dict[str, float]] = defaultdict(lambda: defaultdict(float))
        for cell in cells:
            delivered = incoming_queues[cell['name']].pop(cycle_index, 0.0)
            role_input = input_pulses[cell['role']] if cell['layer_index'] == 0 else 0.0
            recursive_feedback = cell['self_weight'] * cell['last_emitted_pulse']
            matrix_feedback = matrix['support_gain'] * matrix['field_charge']
            incoming = role_input + delivered + recursive_feedback + matrix_feedback
            cell['incoming_last'] = round(incoming, 6)

            if cell['refractory_timer'] > 0:
                cell['refractory_timer'] -= 1
                emitted = 0.0
                cell['membrane_load'] *= 0.85
                cell['inductive_load'] *= 0.92
            else:
                cell['inductive_load'] = round(0.82 * cell['inductive_load'] + cell['inductive_coupling'] * incoming, 6)
                cell['membrane_load'] = round((1.0 - cell['leak_rate']) * cell['membrane_load'] + cell['inductive_load'] + 0.06 * matrix['carry_pool'], 6)
                total_drive = cell['membrane_load'] + 0.45 * cell['inductive_load']
                if total_drive >= cell['threshold']:
                    emitted = round(min(1.35, 0.62 * total_drive + 0.18 * input_pulses.get(cell['role'], 0.0)), 6)
                    cell['membrane_load'] = round(0.26 * cell['membrane_load'], 6)
                    cell['inductive_load'] = round(0.64 * cell['inductive_load'], 6)
                    cell['refractory_timer'] = cell['refractory_steps']
                    cell['spike_count'] += 1
                else:
                    emitted = 0.0

            mirror_capture = 0.18 * incoming + 0.16 * emitted + 0.04 * matrix['field_charge']
            cell['mirror_pool'] = round(min(cell['unit_capacity'], 0.88 * cell['mirror_pool'] + mirror_capture), 6)
            cell['last_emitted_pulse'] = emitted
            role_emissions[cell['layer_index']][cell['role']] += emitted

            for link in links:
                if link['source'] != cell['name'] or emitted <= 0.0:
                    continue
                delivered_pulse = max(0.0, emitted * link['weight'] * (1.0 - link['attenuation']))
                arrival = cycle_index + link['delay']
                incoming_queues[link['target']][arrival] = round(incoming_queues[link['target']].get(arrival, 0.0) + delivered_pulse, 6)
                next_schedules.append((link['target'], arrival, delivered_pulse))

        total_emitted = sum(cell['last_emitted_pulse'] for cell in cells)
        total_mirror = sum(cell['mirror_pool'] for cell in cells)
        matrix['diffusion_pool'] = round(0.72 * matrix['diffusion_pool'] + 0.24 * total_emitted, 6)
        matrix['field_charge'] = round(max(0.0, (1.0 - matrix['damping']) * matrix['field_charge'] + 0.18 * total_emitted + 0.08 * matrix['diffusion_pool']), 6)
        matrix['mirror_field_pool'] = round(0.78 * matrix['mirror_field_pool'] + 0.10 * total_mirror, 6)
        matrix['carry_pool'] = round(0.66 * matrix['carry_pool'] + 0.12 * matrix['field_charge'] + 0.04 * matrix['mirror_field_pool'], 6)
        layer_history.append({
            'cycle_index': cycle_index,
            'matrix_field_charge': matrix['field_charge'],
            'matrix_carry_pool': matrix['carry_pool'],
            'total_emitted_pulse': round(total_emitted, 6),
            'total_mirror_pool': round(total_mirror, 6),
            'layer_role_emissions': {str(k): {rk: round(rv, 6) for rk, rv in v.items()} for k, v in role_emissions.items()},
            'scheduled_count': len(next_schedules),
        })

    total_capacity = round(sum(cell['unit_capacity'] for cell in cells), 6)
    capacity_margin = round(total_capacity - targets['effective_target'], 6)
    mirror_total = round(sum(cell['mirror_pool'] for cell in cells), 6)
    mirror_capacity_total = round(sum(cell['unit_capacity'] for cell in cells), 6)
    mirror_pool_load_ratio = round(_clip01(mirror_total / mirror_capacity_total if mirror_capacity_total else 0.0), 6)
    recursive_weight_pressure = round(sum(cell['self_weight'] for cell in cells) / len(cells), 6)
    inductive_total = sum(cell['inductive_load'] for cell in cells)
    pulse_total = sum(abs(cell['last_emitted_pulse']) for cell in cells)
    if max(inductive_total, pulse_total) == 0.0:
        pulse_match_score = 0.0
    else:
        pulse_match_score = round(1.0 - abs(inductive_total - pulse_total) / max(inductive_total, pulse_total), 6)

    projection = 'capacity-satisfied'
    if capacity_margin < 0.0:
        projection = 'capacity-soft'
    if mirror_pool_load_ratio >= 0.82:
        projection = 'mirror-overloaded'

    return {
        'version': 'v217',
        'design_basis': {
            'cell_basis': 'leaky_inductive_pulse_integrator',
            'link_basis': 'static_delayed_pulse_link',
            'matrix_basis': 'diffusive_reactive_support_matrix',
            'polarity': 'none',
            'sensitivity_differentiation': 'disabled',
            'memristive_enabled': False,
            'mirror_strategy': 'mirror_pool_per_meta_neural_unit',
            'recursive_mode': 'multi_level_recursive_self_weighting',
        },
        'unit_information_target': targets,
        'cell_count': len(cells),
        'link_count': len(links),
        'recursive_depth': recursive_depth,
        'replication': replication,
        'total_information_capacity': total_capacity,
        'capacity_satisfied': total_capacity >= targets['effective_target'],
        'capacity_margin': capacity_margin,
        'mirror_capture_total': mirror_total,
        'mirror_pool_load_ratio': mirror_pool_load_ratio,
        'recursive_weight_pressure': recursive_weight_pressure,
        'pulse_inductance_match_score': pulse_match_score,
        'meta_neural_projection': projection,
        'matrix_summary': {
            'field_charge': round(matrix['field_charge'], 6),
            'diffusion_pool': round(matrix['diffusion_pool'], 6),
            'mirror_field_pool': round(matrix['mirror_field_pool'], 6),
            'carry_pool': round(matrix['carry_pool'], 6),
        },
        'layer_history': layer_history,
        'cells_sample': [
            {
                'name': cell['name'],
                'layer_index': cell['layer_index'],
                'role': cell['role'],
                'membrane_load': cell['membrane_load'],
                'inductive_load': cell['inductive_load'],
                'mirror_pool': cell['mirror_pool'],
                'unit_capacity': cell['unit_capacity'],
                'spike_count': cell['spike_count'],
            }
            for cell in cells[: min(8, len(cells))]
        ],
        'links_sample': links[: min(10, len(links))],
        'operator_preconditions': {
            'semantic_authority': 'external_reader_audit_only',
            'information_chain_binding_required': True,
            'whole_trajectory_carry_target': True,
            'snapshot_shortcut_is_optimization_only': True,
        },
        'diagnostic_metrics': {
            'meta_capacity_margin': capacity_margin,
            'mirror_pool_load_ratio': mirror_pool_load_ratio,
            'recursive_weight_pressure': recursive_weight_pressure,
            'pulse_inductance_match_score': pulse_match_score,
        },
    }
