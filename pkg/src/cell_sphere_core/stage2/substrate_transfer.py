from __future__ import annotations

from typing import Any, Dict, List

from .tk_exception import assess_tk_exception


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def build_substrate_transition(
    prev_entry: Dict[str, Any],
    next_entry: Dict[str, Any],
    next_step_index: int,
) -> Dict[str, Any]:
    prev_strata = prev_entry['interface_bundle_discrete_strata']
    next_strata = next_entry['interface_bundle_discrete_strata']

    measurement_retention = _clip01(
        1.0 - abs(
            float(next_strata['measurement']['capture_strength'])
            - float(prev_strata['measurement']['capture_strength'])
        )
    )
    coupling_retention = _clip01(
        1.0 - abs(
            float(next_strata['coupling']['capture_strength'])
            - float(prev_strata['coupling']['capture_strength'])
        )
    )
    observability_retention = _clip01(
        1.0 - abs(
            float(next_strata['observability']['capture_strength'])
            - float(prev_strata['observability']['capture_strength'])
        )
    )
    temporal_retention = _clip01(0.55 * float(next_entry['temporal_continuity']) + 0.45 * float(prev_entry['temporal_continuity']))

    information_retention_ratio = round(
        0.28 * measurement_retention
        + 0.27 * coupling_retention
        + 0.25 * observability_retention
        + 0.20 * temporal_retention,
        6,
    )
    leakage_ratio = round(max(0.0, 1.0 - information_retention_ratio), 6)
    latent_remainder_ratio = round(
        _clip01(
            0.44 * leakage_ratio
            + 0.32 * float(next_entry['substrate_record_gap'])
            + 0.24 * max(0.0, float(next_entry['state_displacement']) - 0.08)
        ),
        6,
    )
    conserved_information_mass = round(min(float(prev_entry['state_information_mass']), float(next_entry['state_information_mass'])) * information_retention_ratio, 6)
    dissipated_information_mass = round(float(prev_entry['state_information_mass']) * leakage_ratio, 6)
    reintroduced_information_mass = round(float(next_entry['state_information_mass']) * latent_remainder_ratio, 6)

    channel_correspondence: List[Dict[str, Any]] = [
        {
            'channel': 'measurement',
            'prev_capture': round(float(prev_strata['measurement']['capture_strength']), 6),
            'next_capture': round(float(next_strata['measurement']['capture_strength']), 6),
            'retention_ratio': round(measurement_retention, 6),
            'note': 'physical deformation and radial-motion sampling retained across adjacent slices',
        },
        {
            'channel': 'coupling',
            'prev_capture': round(float(prev_strata['coupling']['capture_strength']), 6),
            'next_capture': round(float(next_strata['coupling']['capture_strength']), 6),
            'retention_ratio': round(coupling_retention, 6),
            'note': 'interface transport and anchor-relay agreement carried forward across adjacent slices',
        },
        {
            'channel': 'observability',
            'prev_capture': round(float(prev_strata['observability']['capture_strength']), 6),
            'next_capture': round(float(next_strata['observability']['capture_strength']), 6),
            'retention_ratio': round(observability_retention, 6),
            'note': 'readable face of the hidden substrate trace remains partial and can overcompress or leak',
        },
    ]

    if latent_remainder_ratio >= 0.42:
        dominant_mode = 'latent_reinstantiation'
        dominant_note = 'unresolved substrate remainder is strong enough to press into the next slice rather than disappearing'
    elif leakage_ratio >= 0.35:
        dominant_mode = 'dissipative_drift'
        dominant_note = 'cross-slice transfer loses too much information mass and drifts before semantic recognition'
    else:
        dominant_mode = 'retained_transition'
        dominant_note = 'most substrate-carried information is retained into the next slice'

    transition_exception = assess_tk_exception({
        'substrate_record_gap': float(next_entry['substrate_record_gap']),
        'temporal_continuity': float(next_entry['temporal_continuity']),
        'observability_capture': float(next_strata['observability']['capture_strength']),
        'information_retention_ratio': information_retention_ratio,
        'latent_remainder_ratio': latent_remainder_ratio,
    })

    return {
        'step_pair': [int(prev_entry['step_index']), int(next_step_index)],
        'information_retention_ratio': information_retention_ratio,
        'information_leakage_ratio': leakage_ratio,
        'latent_remainder_ratio': latent_remainder_ratio,
        'conserved_information_mass': conserved_information_mass,
        'dissipated_information_mass': dissipated_information_mass,
        'reintroduced_information_mass': reintroduced_information_mass,
        'dominant_mode': dominant_mode,
        'dominant_transition_mode': dominant_mode,
        'dominant_note': dominant_note,
        'tk_exception': transition_exception,
        'channel_correspondence': channel_correspondence,
        'strict_transfer_accounting': {
            'conserved': conserved_information_mass,
            'dissipated': dissipated_information_mass,
            'reintroduced': reintroduced_information_mass,
        },
    }


def metric_overrides_from_transition(entry: Dict[str, Any]) -> Dict[str, float]:
    return {
        'information_retention_ratio': float(entry['information_retention_ratio']),
        'information_leakage_ratio': float(entry['information_leakage_ratio']),
        'latent_remainder_ratio': float(entry['latent_remainder_ratio']),
    }
