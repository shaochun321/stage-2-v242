from __future__ import annotations

from typing import Any, Dict

from .tk_exception import assess_tk_exception


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def build_substrate_trace_entry(
    step_index: int,
    cells: Dict[str, dict],
    stimulus: Dict[str, float],
    metrics: Dict[str, float],
    ledger_event_count: int,
    prev_entry: Dict[str, Any] | None = None,
) -> Dict[str, Any]:
    s0 = cells['s0']['signal']
    o0 = cells['o0']['signal']
    p0 = cells['p0']['signal']
    r0 = cells['r0']['signal']
    b0 = cells['b0']['signal']

    primitive = {
        'strain': round(float(s0['strain']), 6),
        'interface_flux': round(float(b0['interface_flux']), 6),
        'carrier_density': round(float(p0['carrier_density']), 6),
        'anchor_potential': round(float(o0['anchor_potential']), 6),
        'residual_load': round(float(r0['residual_load']), 6),
        'shell0_bias': round(float(stimulus['shell0_bias']), 6),
    }
    physical_bottom = {
        'force_density': round(0.72 * primitive['strain'] + 0.28 * primitive['residual_load'], 6),
        'accel_norm': round(abs(primitive['interface_flux'] - primitive['carrier_density']) + 0.25 * primitive['shell0_bias'], 6),
        'compression': round(max(0.0, primitive['strain'] - 0.22 * primitive['anchor_potential']), 6),
        'sag': round(max(0.0, primitive['residual_load'] - 0.18 * primitive['anchor_potential']), 6),
        'radial_motion': round(0.64 * primitive['carrier_density'] + 0.24 * primitive['interface_flux'], 6),
        'tangential_motion': round(0.68 * primitive['shell0_bias'] + 0.32 * abs(primitive['anchor_potential'] - primitive['carrier_density']), 6),
    }

    measurement_capture = _clip01(
        0.48 * physical_bottom['force_density']
        + 0.24 * physical_bottom['compression']
        + 0.18 * physical_bottom['radial_motion']
        + 0.10 * min(1.0, 0.3 * ledger_event_count)
    )
    coupling_capture = _clip01(
        0.40 * primitive['interface_flux']
        + 0.34 * primitive['carrier_density']
        + 0.16 * (1.0 - min(1.0, metrics['alignment_gap']))
        + 0.10 * metrics['transport_coherence']
    )
    observability_capture = _clip01(
        0.42 * metrics['classification_margin']
        + 0.28 * metrics['transport_coherence']
        + 0.18 * (1.0 - min(1.0, metrics['shell_stress']))
        + 0.12 * (1.0 - min(1.0, metrics['residual_excess']))
    )
    sampled_fraction = round((measurement_capture + coupling_capture + observability_capture) / 3.0, 6)
    record_gap = round(max(0.0, 1.0 - sampled_fraction), 6)

    if prev_entry is None:
        temporal_continuity = 1.0
        state_displacement = 0.0
    else:
        prev = prev_entry['primitive_state']
        keys = list(primitive.keys())
        avg_delta = sum(abs(primitive[k] - float(prev[k])) for k in keys) / len(keys)
        state_displacement = round(avg_delta, 6)
        temporal_continuity = round(_clip01(1.0 - 1.15 * avg_delta), 6)

    state_information_mass = round(
        0.75 * physical_bottom['force_density']
        + 0.55 * physical_bottom['compression']
        + 0.52 * physical_bottom['radial_motion']
        + 0.48 * physical_bottom['tangential_motion']
        + 0.35 * measurement_capture
        + 0.30 * coupling_capture
        + 0.25 * observability_capture
        + 0.10 * temporal_continuity,
        6,
    )

    tk_exception = assess_tk_exception({
        'substrate_record_gap': record_gap,
        'temporal_continuity': temporal_continuity,
        'observability_capture': observability_capture,
        'information_retention_ratio': 1.0 if prev_entry is None else max(0.0, 1.0 - 0.55 * state_displacement),
        'latent_remainder_ratio': 0.0,
    })

    return {
        'step_index': step_index,
        'primitive_state': primitive,
        'physical_bottom': physical_bottom,
        'interface_bundle_discrete_strata': {
            'measurement': {
                'capture_strength': round(measurement_capture, 6),
                'channels': ['force_density', 'compression', 'radial_motion'],
                'note': 'boundary-layer measurement stratum sampling bottom physical deformation and motion',
            },
            'coupling': {
                'capture_strength': round(coupling_capture, 6),
                'channels': ['interface_flux', 'carrier_density', 'anchor_potential'],
                'note': 'boundary-layer coupling stratum carrying interfacial transport agreement',
            },
            'observability': {
                'capture_strength': round(observability_capture, 6),
                'channels': ['classification_margin', 'transport_coherence', 'shell_stress'],
                'note': 'boundary-layer observability stratum exposing only a partial readable face of the hidden substrate trace',
            },
        },
        'sampled_fraction': sampled_fraction,
        'substrate_record_gap': record_gap,
        'temporal_continuity': temporal_continuity,
        'state_displacement': state_displacement,
        'state_information_mass': state_information_mass,
        'tk_exception': tk_exception,
        'hidden_record_assumption': 'current system does not directly see the full substrate trace; it only sees interface-bundle discrete strata and downstream reorganizations',
    }


def metric_overrides_from_substrate(entry: Dict[str, Any]) -> Dict[str, float]:
    strata = entry['interface_bundle_discrete_strata']
    return {
        'measurement_capture': float(strata['measurement']['capture_strength']),
        'coupling_capture': float(strata['coupling']['capture_strength']),
        'observability_capture': float(strata['observability']['capture_strength']),
        'temporal_continuity': float(entry['temporal_continuity']),
        'substrate_record_gap': float(entry['substrate_record_gap']),
        'substrate_state_information_mass': float(entry['state_information_mass']),
    }
