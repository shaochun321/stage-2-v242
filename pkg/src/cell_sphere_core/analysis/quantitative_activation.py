from __future__ import annotations

from dataclasses import dataclass, asdict
from math import tanh
from statistics import mean
from typing import Dict, List, Any


def _clamp01(x: float) -> float:
    return max(0.0, min(1.0, float(x)))


def _bucket(x: float) -> str:
    if x < 0.25:
        return "low"
    if x < 0.6:
        return "medium"
    return "high"


@dataclass
class QuantitativeActivationPacket:
    stage: str
    level: float
    persistence: float
    focus: float
    location_kind: str
    location_value: Any
    notes: str

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        d["level_bucket"] = _bucket(self.level)
        d["persistence_bucket"] = _bucket(self.persistence)
        d["focus_bucket"] = _bucket(self.focus)
        return d


def packet_from_mechanical_sensor(sensor: Dict[str, Any]) -> QuantitativeActivationPacket:
    force = mean(sensor.get("band_force_density", [0.0]))
    radial = mean(abs(x) for x in sensor.get("band_radial_speed", [0.0]))
    tangential = mean(abs(x) for x in sensor.get("band_tangential_speed", [0.0]))
    sag = mean(sensor.get("band_sag", [0.0]))
    level = _clamp01(tanh(0.012 * force + 0.06 * sensor.get("global_accel_norm", 0.0)))
    persistence = _clamp01(radial / (radial + tangential + 1e-6))
    focus = _clamp01(tanh(2.0 * max(sensor.get("band_force_density", [0.0])) / (force + 1e-6) + 4.0 * sag) / tanh(6.0))
    band_force = sensor.get("band_force_density", [0.0])
    dominant_band = max(range(len(band_force)), key=lambda i: band_force[i]) if band_force else None
    return QuantitativeActivationPacket(
        stage="mechanical_sensor",
        level=level,
        persistence=persistence,
        focus=focus,
        location_kind="explicit_radial_band",
        location_value=dominant_band,
        notes="body-native force and motion proxy before semantic compression",
    )


def packet_from_process_state(process: Dict[str, Any]) -> QuantitativeActivationPacket:
    level = _clamp01(process.get("motion_index", 0.0) * 2.4)
    persistence = _clamp01(process.get("motion_confidence", 0.0))
    focus = _clamp01(max(process.get("dipole_ratio", 0.0), process.get("quadrupole_ratio", 0.0)))
    return QuantitativeActivationPacket(
        stage="process_state",
        level=level,
        persistence=persistence,
        focus=focus,
        location_kind="compressed_location_not_explicit",
        location_value=None,
        notes="dominant mode kept, explicit radial placement compressed into multipole ratios",
    )


def packet_from_external_readout(readout: Dict[str, Any]) -> QuantitativeActivationPacket:
    channels = [
        float(readout.get("translation_channel", 0.0)),
        float(readout.get("rotation_channel", 0.0)),
        float(readout.get("static_channel", 0.0)),
    ]
    total = sum(channels) + 1e-6
    level = _clamp01(max(channels) * 2.0)
    persistence = _clamp01(readout.get("channel_margin", 0.0) * 2.0)
    focus = _clamp01(max(channels) / total)
    shell_responses = readout.get("shell_responses", [])
    location_value = None
    if shell_responses:
        best = max(shell_responses, key=lambda row: row.get("response", 0.0))
        location_value = best.get("shell")
    return QuantitativeActivationPacket(
        stage="external_readout",
        level=level,
        persistence=persistence,
        focus=focus,
        location_kind="virtual_shell_location",
        location_value=location_value,
        notes="reader re-introduces location as shell-role rather than raw radial band",
    )


def packet_from_interface_network(interface: Dict[str, Any], mirror_summary: Dict[str, Any]) -> QuantitativeActivationPacket:
    gc = interface.get("global_channels", {})
    level = _clamp01(max(float(gc.get("axial_flux", 0.0)), float(gc.get("swirl_flux", 0.0)), float(gc.get("transfer_potential", 0.0))) * 2.2)
    persistence = _clamp01(float(mirror_summary.get("mean_shell_strength", 0.0)) * 8.0)
    layers = interface.get("layer_summaries", [])
    if layers:
        dominant = max(layers, key=lambda row: row.get("bundle_energy", 0.0))
        focus = _clamp01(float(dominant.get("coherence", 0.0)))
        location_value = dominant.get("shell_index")
    else:
        focus = 0.0
        location_value = None
    return QuantitativeActivationPacket(
        stage="interface_network",
        level=level,
        persistence=persistence,
        focus=focus,
        location_kind="protocol_layer_location",
        location_value=location_value,
        notes="interface protocol re-materializes activation as layer-indexed transport channels",
    )


def build_quantitative_activation_chain(case_name: str, case_payload: Dict[str, Any]) -> Dict[str, Any]:
    sensor = packet_from_mechanical_sensor(case_payload["mechanical_sensor"])
    process = packet_from_process_state(case_payload["process_state"])
    readout = packet_from_external_readout(case_payload["external_readout"])
    interface = packet_from_interface_network(case_payload["interface_network"], case_payload["mirror_shell_summary"])
    packets = [sensor, process, readout, interface]
    level_buckets = [p.to_dict()["level_bucket"] for p in packets]
    persistence_buckets = [p.to_dict()["persistence_bucket"] for p in packets]
    return {
        "case": case_name,
        "packets": [p.to_dict() for p in packets],
        "summary": {
            "coarse_level_preserved": len(set(level_buckets)) <= 2,
            "coarse_persistence_preserved": len(set(persistence_buckets)) <= 2,
            "location_loss_pattern": [p.location_kind for p in packets],
            "activation_definition": "bounded intensity and persistence sufficient for downstream symbol assignment",
        },
    }


def summarize_activation_chains(chains: List[Dict[str, Any]]) -> Dict[str, Any]:
    return {
        "cases_total": len(chains),
        "coarse_level_preserved_cases": sum(1 for c in chains if c["summary"]["coarse_level_preserved"]),
        "coarse_persistence_preserved_cases": sum(1 for c in chains if c["summary"]["coarse_persistence_preserved"]),
        "location_loss_pattern": "explicit_radial_band -> compressed_location_not_explicit -> virtual_shell_location -> protocol_layer_location",
    }


def select_active_index(motion_trace: List[Dict[str, Any]], readout_trace: List[Dict[str, Any]]) -> int:
    active_indices = [i for i, row in enumerate(motion_trace) if row.get("stimulus_active", False)]
    if active_indices:
        return max(active_indices, key=lambda i: float(motion_trace[i].get("motion_index", 0.0)))
    return max(range(len(motion_trace)), key=lambda i: float(readout_trace[i].get("magnitude_channel", 0.0)))


def build_quantitative_activation_chain_from_traces(
    case_name: str,
    sensor_trace: List[Dict[str, Any]],
    motion_trace: List[Dict[str, Any]],
    readout_trace: List[Dict[str, Any]],
    interface_trace: List[Dict[str, Any]],
) -> Dict[str, Any]:
    idx = select_active_index(motion_trace, readout_trace)
    sensor = packet_from_mechanical_sensor(sensor_trace[idx])
    process = packet_from_process_state(motion_trace[idx])
    readout = packet_from_external_readout(readout_trace[idx])
    layered = interface_trace[idx]["tracks"]["layered_coupling_track"]
    mirror_stub = {"mean_shell_strength": float(layered.get("global_channels", {}).get("transfer_potential", 0.0)) / 4.0}
    interface = packet_from_interface_network(layered, mirror_stub)
    packets = [sensor, process, readout, interface]
    level_buckets = [p.to_dict()["level_bucket"] for p in packets]
    persistence_buckets = [p.to_dict()["persistence_bucket"] for p in packets]
    return {
        "case": case_name,
        "active_index": idx,
        "active_time": float(motion_trace[idx].get("time", idx)),
        "packets": [p.to_dict() for p in packets],
        "summary": {
            "coarse_level_preserved": len(set(level_buckets)) <= 2,
            "coarse_persistence_preserved": len(set(persistence_buckets)) <= 2,
            "location_loss_pattern": [p.location_kind for p in packets],
            "activation_definition": "bounded intensity and persistence sufficient for downstream symbol assignment",
            "body_native_stages": ["mechanical_sensor", "process_state"],
            "reader_reorganized_stages": ["external_readout", "interface_network"],
            "reader_reorganization_boundary": "external_readout",
        },
    }


def summarize_activation_chains_v164(chains: List[Dict[str, Any]]) -> Dict[str, Any]:
    def _case_is_reorganized(chain: Dict[str, Any]) -> bool:
        packets = {p["stage"]: p for p in chain["packets"]}
        return packets["mechanical_sensor"]["location_kind"] != packets["external_readout"]["location_kind"]

    return {
        "cases_total": len(chains),
        "coarse_level_preserved_cases": sum(1 for c in chains if c["summary"]["coarse_level_preserved"]),
        "coarse_persistence_preserved_cases": sum(1 for c in chains if c["summary"]["coarse_persistence_preserved"]),
        "reader_reorganized_cases": sum(1 for c in chains if _case_is_reorganized(c)),
        "body_native_to_reader_boundary": "mechanical_sensor/process_state -> external_readout/interface_network",
        "location_loss_pattern": "explicit_radial_band -> compressed_location_not_explicit -> virtual_shell_location -> protocol_layer_location",
    }


# --- v165: activation transport profile ---

def _mean(values):
    values = list(values)
    return sum(values) / len(values) if values else 0.0


def _support_fraction(values, threshold):
    values = list(values)
    if not values:
        return 0.0
    active = sum(1 for v in values if float(v) >= threshold)
    return active / len(values)


def _half_peak_persistence(active_values, baseline):
    active_values = [float(v) for v in active_values]
    if not active_values:
        return 0.0
    peak = max(active_values)
    threshold = baseline + 0.5 * max(peak - baseline, 0.0)
    return sum(1 for v in active_values if v >= threshold) / len(active_values)


def _recovery_completion(post_values, baseline, active_peak):
    post_values = [float(v) for v in post_values]
    if not post_values:
        return 0.0
    final = _mean(post_values[-3:])
    denom = max(active_peak - baseline, 1e-9)
    return _clamp01((active_peak - final) / denom)


def _normalize_delta(delta, scale):
    return _clamp01(0.5 + 0.5 * tanh(delta / max(scale, 1e-9)))


def _sensor_scalar(row):
    force = _mean(row.get('band_force_density', []))
    radial = _mean(abs(x) for x in row.get('band_radial_speed', []))
    sag = _mean(row.get('band_sag', []))
    return 0.01 * force + radial + 0.5 * sag


def _sensor_support(row):
    bands = [float(v) for v in row.get('band_force_density', [])]
    if not bands:
        return 0.0
    peak = max(bands)
    return _support_fraction(bands, 0.5 * peak)


def _process_scalar(row):
    return float(row.get('motion_index', 0.0))


def _process_support(row):
    comps = [
        float(row.get('monopole_energy', 0.0)),
        float(row.get('dipole_energy', 0.0)),
        float(row.get('quadrupole_energy', 0.0)),
    ]
    peak = max(comps) if comps else 0.0
    return _support_fraction(comps, 0.25 * peak if peak > 0 else 1.0)


def _readout_scalar(row):
    return float(row.get('magnitude_channel', 0.0))


def _readout_support(row):
    chans = [
        float(row.get('static_channel', 0.0)),
        float(row.get('translation_channel', 0.0)),
        float(row.get('rotation_channel', 0.0)),
    ]
    peak = max(chans) if chans else 0.0
    return _support_fraction(chans, 0.5 * peak if peak > 0 else 1.0)


def _interface_scalar(row):
    gc = row['tracks']['layered_coupling_track']['global_channels']
    return max(float(gc.get('axial_flux', 0.0)), float(gc.get('swirl_flux', 0.0)), float(gc.get('transfer_potential', 0.0)))


def _interface_support(row):
    layers = row['tracks']['layered_coupling_track'].get('layer_summaries', [])
    energies = [float(layer.get('spatial_metrics', {}).get('bundle_energy', 0.0)) for layer in layers]
    peak = max(energies) if energies else 0.0
    return _support_fraction(energies, 0.5 * peak if peak > 0 else 1.0)


def _location_kind_for_stage(stage):
    return {
        'mechanical_sensor': 'explicit_radial_band',
        'process_state': 'compressed_location_not_explicit',
        'external_readout': 'virtual_shell_location',
        'interface_network': 'protocol_layer_location',
    }[stage]


def _stage_support_kind(stage):
    return {
        'mechanical_sensor': 'radial_band_support',
        'process_state': 'multipole_mode_support',
        'external_readout': 'channel_support',
        'interface_network': 'layer_transport_support',
    }[stage]


def _notes_for_stage(stage):
    return {
        'mechanical_sensor': 'closest body-native activation estimate from force, radial motion, and band spread',
        'process_state': 'compresses explicit geometry into multipole mode participation and motion index',
        'external_readout': 'reorganizes activation into semantic channels and virtual shell roles',
        'interface_network': 're-materializes activation as transport over protocol layers and channel flux',
    }[stage]


def _build_transport_packet(stage, rows, active_idx, inactive_idx, post_idx, scalar_fn, support_fn, prev_amplitude=None):
    baseline = _mean(scalar_fn(rows[i]) for i in inactive_idx) if inactive_idx else 0.0
    active_values = [scalar_fn(rows[i]) for i in active_idx]
    active_peak = max(active_values) if active_values else baseline
    amplitude = _normalize_delta(active_peak - baseline, abs(baseline) + 0.25)
    persistence = _half_peak_persistence(active_values, baseline)
    active_support = _mean(support_fn(rows[i]) for i in active_idx) if active_idx else 0.0
    recovery = _recovery_completion([scalar_fn(rows[i]) for i in post_idx], baseline, active_peak)
    if prev_amplitude is None:
        transport_efficiency = 1.0
    else:
        transport_efficiency = _clamp01(amplitude / max(prev_amplitude, 1e-6))
    return {
        'stage': stage,
        'amplitude': amplitude,
        'amplitude_bucket': _bucket(amplitude),
        'persistence': persistence,
        'persistence_bucket': _bucket(persistence),
        'support': active_support,
        'support_bucket': _bucket(active_support),
        'recovery': recovery,
        'recovery_bucket': _bucket(recovery),
        'transport_efficiency': transport_efficiency,
        'location_kind': _location_kind_for_stage(stage),
        'support_kind': _stage_support_kind(stage),
        'notes': _notes_for_stage(stage),
    }


def build_activation_transport_profile_from_traces(
    case_name: str,
    sensor_trace: List[Dict[str, Any]],
    motion_trace: List[Dict[str, Any]],
    readout_trace: List[Dict[str, Any]],
    interface_trace: List[Dict[str, Any]],
) -> Dict[str, Any]:
    active_idx = [i for i, row in enumerate(motion_trace) if row.get('stimulus_active', False)]
    inactive_idx = [i for i in range(len(motion_trace)) if i not in active_idx]
    post_idx = [i for i in inactive_idx if i > (max(active_idx) if active_idx else -1)]

    sensor = _build_transport_packet('mechanical_sensor', sensor_trace, active_idx, inactive_idx, post_idx, _sensor_scalar, _sensor_support, None)
    process = _build_transport_packet('process_state', motion_trace, active_idx, inactive_idx, post_idx, _process_scalar, _process_support, sensor['amplitude'])
    readout = _build_transport_packet('external_readout', readout_trace, active_idx, inactive_idx, post_idx, _readout_scalar, _readout_support, process['amplitude'])
    interface = _build_transport_packet('interface_network', interface_trace, active_idx, inactive_idx, post_idx, _interface_scalar, _interface_support, readout['amplitude'])
    packets = [sensor, process, readout, interface]
    return {
        'case': case_name,
        'packets': packets,
        'summary': {
            'amplitude_chain': [p['amplitude_bucket'] for p in packets],
            'persistence_chain': [p['persistence_bucket'] for p in packets],
            'support_chain': [p['support_bucket'] for p in packets],
            'recovery_chain': [p['recovery_bucket'] for p in packets],
            'body_native_stages': ['mechanical_sensor', 'process_state'],
            'reader_reorganized_stages': ['external_readout', 'interface_network'],
            'reader_reorganization_boundary': 'external_readout',
            'explicit_to_reorganized_location': [p['location_kind'] for p in packets],
            'activation_items': ['amplitude', 'persistence', 'support', 'recovery', 'transport_efficiency'],
        },
    }


def summarize_activation_transport_profiles(profiles: List[Dict[str, Any]]) -> Dict[str, Any]:
    def _all_preserved(profile, field):
        vals = [pkt[f'{field}_bucket'] for pkt in profile['packets']]
        return len(set(vals)) <= 2

    return {
        'cases_total': len(profiles),
        'amplitude_preserved_cases': sum(1 for p in profiles if _all_preserved(p, 'amplitude')),
        'persistence_preserved_cases': sum(1 for p in profiles if _all_preserved(p, 'persistence')),
        'support_preserved_cases': sum(1 for p in profiles if _all_preserved(p, 'support')),
        'reader_reorganized_cases': sum(1 for p in profiles if p['summary']['reader_reorganization_boundary'] == 'external_readout'),
        'preserved_items': ['amplitude', 'persistence'],
        'lossy_or_rewritten_items': ['support', 'location_kind'],
        'chain_statement': 'body-native activation is best preserved as amplitude/persistence; support and location are compressed then reorganized upstream of external_readout',
    }

# --- v166: activation component profile ---

def _dominant_component(components: Dict[str, float]) -> str:
    if not components:
        return 'none'
    return max(components, key=lambda k: components[k])


def _component_delta(rows, active_idx, inactive_idx, fn):
    baseline = _mean(fn(rows[i]) for i in inactive_idx) if inactive_idx else 0.0
    active_values = [fn(rows[i]) for i in active_idx]
    active_peak = max(active_values) if active_values else baseline
    return _normalize_delta(active_peak - baseline, abs(baseline) + 0.25)


def _sensor_component_fns():
    return {
        'stress_load': lambda row: _mean(row.get('band_force_density', [])) + 0.25 * float(row.get('global_accel_norm', 0.0)),
        'deformation_load': lambda row: _mean(abs(x) for x in row.get('band_compression', [])) + _mean(row.get('band_sag', [])),
        'motion_flow': lambda row: _mean(abs(x) for x in row.get('band_radial_speed', [])) + 0.5 * _mean(abs(x) for x in row.get('band_tangential_speed', [])),
    }


def _process_component_fns():
    return {
        'stress_memory': lambda row: float(row.get('force_magnitude_index', 0.0)) + 0.35 * float(row.get('memory_force_ema', 0.0)),
        'motion_flow': lambda row: float(row.get('motion_index', 0.0)) + 0.35 * float(row.get('memory_motion_ema', 0.0)),
        'structural_coherence': lambda row: max(float(row.get('dipole_ratio', 0.0)), float(row.get('quadrupole_ratio', 0.0))) * float(row.get('motion_confidence', 0.0)),
    }


def _readout_component_fns():
    return {
        'channelization': lambda row: float(row.get('magnitude_channel', 0.0)),
        'classification_margin': lambda row: float(row.get('channel_margin', 0.0)) + 0.25 * float(row.get('readout_confidence', 0.0)),
        'shell_virtualization': lambda row: max((float(s.get('response', 0.0)) for s in row.get('shell_responses', [])), default=0.0),
    }


def _interface_component_fns():
    return {
        'protocol_transport': lambda row: max(
            float(row['tracks']['layered_coupling_track']['global_channels'].get('axial_flux', 0.0)),
            float(row['tracks']['layered_coupling_track']['global_channels'].get('swirl_flux', 0.0)),
            float(row['tracks']['layered_coupling_track']['global_channels'].get('transfer_potential', 0.0)),
        ),
        'propagation_coherence': lambda row: _mean(
            float(layer.get('spatial_metrics', {}).get('coherence', 0.0))
            for layer in row['tracks']['layered_coupling_track'].get('layer_summaries', [])
        ),
        'layer_relocation': lambda row: max(
            (float(layer.get('spatial_metrics', {}).get('bundle_energy', 0.0)) for layer in row['tracks']['layered_coupling_track'].get('layer_summaries', [])),
            default=0.0,
        ),
    }


def _stage_role(stage: str) -> str:
    return {
        'mechanical_sensor': 'body_native_leaning',
        'process_state': 'body_native_leaning',
        'external_readout': 'reader_reorganized',
        'interface_network': 'reader_reorganized',
    }[stage]


def _build_component_packet(stage, rows, active_idx, inactive_idx, post_idx, scalar_fn, support_fn, component_fns, prev_amplitude=None):
    packet = _build_transport_packet(stage, rows, active_idx, inactive_idx, post_idx, scalar_fn, support_fn, prev_amplitude)
    components = {name: _component_delta(rows, active_idx, inactive_idx, fn) for name, fn in component_fns.items()}
    packet['components'] = components
    packet['component_buckets'] = {k: _bucket(v) for k, v in components.items()}
    packet['primary_component'] = _dominant_component(components)
    packet['stage_role'] = _stage_role(stage)
    return packet


def build_activation_component_profile_from_traces(
    case_name: str,
    sensor_trace: List[Dict[str, Any]],
    motion_trace: List[Dict[str, Any]],
    readout_trace: List[Dict[str, Any]],
    interface_trace: List[Dict[str, Any]],
) -> Dict[str, Any]:
    active_idx = [i for i, row in enumerate(motion_trace) if row.get('stimulus_active', False)]
    inactive_idx = [i for i in range(len(motion_trace)) if i not in active_idx]
    post_idx = [i for i in inactive_idx if i > (max(active_idx) if active_idx else -1)]

    sensor = _build_component_packet('mechanical_sensor', sensor_trace, active_idx, inactive_idx, post_idx, _sensor_scalar, _sensor_support, _sensor_component_fns(), None)
    process = _build_component_packet('process_state', motion_trace, active_idx, inactive_idx, post_idx, _process_scalar, _process_support, _process_component_fns(), sensor['amplitude'])
    readout = _build_component_packet('external_readout', readout_trace, active_idx, inactive_idx, post_idx, _readout_scalar, _readout_support, _readout_component_fns(), process['amplitude'])
    interface = _build_component_packet('interface_network', interface_trace, active_idx, inactive_idx, post_idx, _interface_scalar, _interface_support, _interface_component_fns(), readout['amplitude'])
    packets = [sensor, process, readout, interface]
    return {
        'case': case_name,
        'packets': packets,
        'summary': {
            'body_native_primary_chain': [sensor['primary_component'], process['primary_component']],
            'reader_primary_chain': [readout['primary_component'], interface['primary_component']],
            'reader_reorganization_boundary': 'external_readout',
            'body_native_candidates': ['stress_load', 'deformation_load', 'motion_flow', 'stress_memory', 'structural_coherence'],
            'reader_reorganized_candidates': ['channelization', 'classification_margin', 'shell_virtualization', 'protocol_transport', 'propagation_coherence', 'layer_relocation'],
            'statement': 'mechanical_sensor/process_state express body-native leaning activation components; external_readout/interface_network reorganize them into channel/protocol components',
        },
    }


def summarize_activation_component_profiles(profiles: List[Dict[str, Any]]) -> Dict[str, Any]:
    from collections import Counter
    sensor_counts = Counter(p['packets'][0]['primary_component'] for p in profiles)
    process_counts = Counter(p['packets'][1]['primary_component'] for p in profiles)
    readout_counts = Counter(p['packets'][2]['primary_component'] for p in profiles)
    interface_counts = Counter(p['packets'][3]['primary_component'] for p in profiles)
    return {
        'cases_total': len(profiles),
        'sensor_primary_component_counts': dict(sensor_counts),
        'process_primary_component_counts': dict(process_counts),
        'readout_primary_component_counts': dict(readout_counts),
        'interface_primary_component_counts': dict(interface_counts),
        'dominant_body_native_components': sorted(set(sensor_counts) | set(process_counts)),
        'dominant_reader_components': sorted(set(readout_counts) | set(interface_counts)),
        'reader_reorganization_boundary': 'external_readout',
        'chain_statement': 'body-native activation decomposes mainly into stress/deformation/motion/coherence; reader layers recode it as channelization and protocol transport',
    }


# --- v169: primitive mapping matrix ---

def _sensor_primitive_fns():
    return {
        'force_density': lambda row: _mean(float(v) for v in row.get('band_force_density', [])),
        'accel_norm': lambda row: float(row.get('global_accel_norm', 0.0)),
        'compression': lambda row: _mean(abs(float(v)) for v in row.get('band_compression', [])),
        'sag': lambda row: _mean(float(v) for v in row.get('band_sag', [])),
        'radial_motion': lambda row: _mean(abs(float(v)) for v in row.get('band_radial_speed', [])),
        'tangential_motion': lambda row: _mean(abs(float(v)) for v in row.get('band_tangential_speed', [])),
    }


def _process_primitive_fns():
    return {
        'force_index': lambda row: float(row.get('force_magnitude_index', 0.0)),
        'memory_force': lambda row: float(row.get('memory_force_ema', 0.0)),
        'motion_index': lambda row: float(row.get('motion_index', 0.0)),
        'memory_motion': lambda row: float(row.get('memory_motion_ema', 0.0)),
        'mode_contrast': lambda row: abs(float(row.get('dipole_ratio', 0.0)) - float(row.get('quadrupole_ratio', 0.0))) * max(float(row.get('motion_confidence', 0.0)), 0.25),
        'motion_confidence': lambda row: float(row.get('motion_confidence', 0.0)),
    }


def _normalized_component_vector(rows, active_idx, inactive_idx, component_fns):
    comps = {name: _component_delta(rows, active_idx, inactive_idx, fn) for name, fn in component_fns.items()}
    total = sum(comps.values())
    if total <= 1e-9:
        n = max(len(comps), 1)
        norm = {k: 1.0 / n for k in comps}
    else:
        norm = {k: float(v) / total for k, v in comps.items()}
    return comps, norm


def build_primitive_mapping_profile_from_traces(case_name, sensor_trace, motion_trace):
    active_idx = [i for i, row in enumerate(motion_trace) if row.get('stimulus_active', False)]
    inactive_idx = [i for i in range(len(motion_trace)) if i not in active_idx]
    sensor_raw, sensor_norm = _normalized_component_vector(sensor_trace, active_idx, inactive_idx, _sensor_primitive_fns())
    process_raw, process_norm = _normalized_component_vector(motion_trace, active_idx, inactive_idx, _process_primitive_fns())
    mapping = {}
    for s_name, s_w in sensor_norm.items():
        mapping[s_name] = {p_name: round(s_w * p_w, 6) for p_name, p_w in process_norm.items()}
    return {
        'case': case_name,
        'sensor_raw': sensor_raw,
        'sensor_normalized': sensor_norm,
        'process_raw': process_raw,
        'process_normalized': process_norm,
        'mapping_matrix': mapping,
        'sensor_primary': _dominant_component(sensor_raw),
        'process_primary': _dominant_component(process_raw),
    }


def summarize_primitive_mapping_profiles(profiles):
    sensor_names = list(_sensor_primitive_fns().keys())
    process_names = list(_process_primitive_fns().keys())
    matrix = {s: {p: 0.0 for p in process_names} for s in sensor_names}
    for prof in profiles:
        for s in sensor_names:
            for p in process_names:
                matrix[s][p] += float(prof['mapping_matrix'][s][p])
    n = max(len(profiles), 1)
    for s in sensor_names:
        for p in process_names:
            matrix[s][p] = round(matrix[s][p] / n, 6)
    strongest = []
    for s in sensor_names:
        best_p = max(process_names, key=lambda p: matrix[s][p])
        strongest.append({'sensor_primitive': s, 'process_primitive': best_p, 'weight': matrix[s][best_p]})
    strongest.sort(key=lambda x: (-x['weight'], x['sensor_primitive']))
    return {
        'cases_total': len(profiles),
        'sensor_primitives': sensor_names,
        'process_primitives': process_names,
        'average_mapping_matrix': matrix,
        'strongest_sensor_to_process_links': strongest,
        'statement': 'v169 estimates a primitive-to-primitive mapping by averaging normalized active-vs-baseline deltas from sensor primitives into process primitives',
    }
