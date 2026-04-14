from __future__ import annotations

from dataclasses import dataclass
from typing import Any
import math
import numpy as np

_READOUT_SHELL_ORDER = [
    'shell_0_reference',
    'shell_1_translation',
    'shell_2_rotation',
    'shell_3_transition',
]


@dataclass(frozen=True)
class ProjectionEnvelopeSnapshot:
    time: float
    stimulus_mode: str | None
    stimulus_active: bool
    process_motion_class: str
    readout_class: str
    interface_class: str
    translation_channel: float
    rotation_channel: float
    static_channel: float
    discrete_shell_mass: list[float]
    smoothed_shell_mass: list[float]
    discrete_centroid: float
    smoothed_centroid: float
    shell_sharpness: float
    shell_entropy: float
    envelope_density: float
    cross_shell_drift: float
    alignment_gap: float
    direction_vector: list[float]

    def to_dict(self) -> dict[str, Any]:
        return {
            'time': float(self.time),
            'stimulus_mode': self.stimulus_mode,
            'stimulus_active': bool(self.stimulus_active),
            'process_motion_class': self.process_motion_class,
            'readout_class': self.readout_class,
            'interface_class': self.interface_class,
            'translation_channel': float(self.translation_channel),
            'rotation_channel': float(self.rotation_channel),
            'static_channel': float(self.static_channel),
            'discrete_shell_mass': [float(v) for v in self.discrete_shell_mass],
            'smoothed_shell_mass': [float(v) for v in self.smoothed_shell_mass],
            'discrete_centroid': float(self.discrete_centroid),
            'smoothed_centroid': float(self.smoothed_centroid),
            'shell_sharpness': float(self.shell_sharpness),
            'shell_entropy': float(self.shell_entropy),
            'envelope_density': float(self.envelope_density),
            'cross_shell_drift': float(self.cross_shell_drift),
            'alignment_gap': float(self.alignment_gap),
            'direction_vector': [float(v) for v in self.direction_vector],
        }


def _clip01(value: float) -> float:
    return float(np.clip(value, 0.0, 1.0))


def shell_mass_from_readout(readout_row: dict[str, Any]) -> np.ndarray:
    mapping = {str(item.get('shell')): float(item.get('response', 0.0)) for item in readout_row.get('shell_responses', [])}
    return np.asarray([mapping.get(name, 0.0) for name in _READOUT_SHELL_ORDER], dtype=np.float64)


def smooth_shell_mass(values: np.ndarray, sigma: float = 0.85) -> np.ndarray:
    arr = np.asarray(values, dtype=np.float64)
    if arr.size == 0:
        return arr.copy()
    positions = np.arange(arr.size, dtype=np.float64)
    kernel = np.exp(-0.5 * ((positions[:, None] - positions[None, :]) / max(sigma, 1e-6)) ** 2)
    kernel /= np.maximum(np.sum(kernel, axis=1, keepdims=True), 1e-12)
    smoothed = kernel @ arr
    total_in = float(np.sum(arr))
    total_out = float(np.sum(smoothed))
    if total_in > 1e-12 and total_out > 1e-12:
        smoothed *= total_in / total_out
    return smoothed


def centroid(values: np.ndarray) -> float:
    arr = np.asarray(values, dtype=np.float64)
    total = float(np.sum(arr))
    if arr.size == 0 or total <= 1e-12:
        return 0.0
    positions = np.arange(arr.size, dtype=np.float64)
    return float(np.sum(arr * positions) / total)


def normalized_entropy(values: np.ndarray) -> float:
    arr = np.asarray(values, dtype=np.float64)
    total = float(np.sum(arr))
    if arr.size == 0 or total <= 1e-12:
        return 0.0
    p = arr / total
    p = p[p > 1e-12]
    if p.size == 0:
        return 0.0
    return float(-np.sum(p * np.log(p)) / math.log(arr.size))


def sharpness(values: np.ndarray) -> float:
    arr = np.asarray(values, dtype=np.float64)
    if arr.size == 0:
        return 0.0
    ordered = sorted((float(v) for v in arr), reverse=True)
    top = ordered[0]
    second = ordered[1] if len(ordered) > 1 else 0.0
    return float(max(top - second, 0.0))


def envelope_density_from_interface(interface_row: dict[str, Any]) -> float:
    agg = interface_row.get('aggregate_channels', {})
    return _clip01(
        0.30 * float(agg.get('magnitude', 0.0))
        + 0.28 * float(agg.get('translation', 0.0))
        + 0.18 * float(agg.get('static', 0.0))
        + 0.14 * float(agg.get('event', 0.0))
        + 0.10 * float(agg.get('polarity_abs', 0.0))
    )


def alignment_gap(process_row: dict[str, Any], readout_row: dict[str, Any], interface_row: dict[str, Any]) -> float:
    agg = interface_row.get('aggregate_channels', {})
    return float(
        abs(float(process_row.get('dipole_ratio', 0.0)) - float(readout_row.get('translation_channel', 0.0)))
        + abs(float(readout_row.get('translation_channel', 0.0)) - float(agg.get('translation', 0.0)))
        + 0.5 * abs(float(process_row.get('static_index', 0.0)) - float(agg.get('static', 0.0)))
    )


def compute_projection_envelope_snapshot(
    process_row: dict[str, Any],
    readout_row: dict[str, Any],
    interface_row: dict[str, Any],
    *,
    sigma: float = 0.85,
) -> ProjectionEnvelopeSnapshot:
    discrete = shell_mass_from_readout(readout_row)
    smoothed = smooth_shell_mass(discrete, sigma=sigma)
    discrete_centroid = centroid(discrete)
    smoothed_centroid = centroid(smoothed)
    return ProjectionEnvelopeSnapshot(
        time=float(process_row.get('time', 0.0)),
        stimulus_mode=process_row.get('stimulus_mode'),
        stimulus_active=bool(process_row.get('stimulus_active', False)),
        process_motion_class=str(process_row.get('motion_class', 'unknown')),
        readout_class=str(readout_row.get('readout_class', 'unknown')),
        interface_class=str(interface_row.get('interface_class', 'unknown')),
        translation_channel=float(readout_row.get('translation_channel', 0.0)),
        rotation_channel=float(readout_row.get('rotation_channel', 0.0)),
        static_channel=float(readout_row.get('static_channel', 0.0)),
        discrete_shell_mass=discrete.tolist(),
        smoothed_shell_mass=smoothed.tolist(),
        discrete_centroid=discrete_centroid,
        smoothed_centroid=smoothed_centroid,
        shell_sharpness=sharpness(discrete),
        shell_entropy=normalized_entropy(discrete),
        envelope_density=envelope_density_from_interface(interface_row),
        cross_shell_drift=float(abs(smoothed_centroid - discrete_centroid)),
        alignment_gap=alignment_gap(process_row, readout_row, interface_row),
        direction_vector=[float(v) for v in interface_row.get('direction_vector', [0.0, 0.0, 0.0])],
    )


def build_projection_envelope_trace(
    process_trace: list[dict[str, Any]],
    readout_trace: list[dict[str, Any]],
    interface_trace: list[dict[str, Any]],
    *,
    sigma: float = 0.85,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for process_row, readout_row, interface_row in zip(process_trace, readout_trace, interface_trace):
        rows.append(
            compute_projection_envelope_snapshot(process_row, readout_row, interface_row, sigma=sigma).to_dict()
        )
    return rows


def summarize_projection_envelope_trace(trace: list[dict[str, Any]]) -> dict[str, Any]:
    if not trace:
        return {
            'num_samples': 0,
            'mean_discrete_centroid': 0.0,
            'mean_smoothed_centroid': 0.0,
            'mean_cross_shell_drift': 0.0,
            'mean_alignment_gap': 0.0,
            'mean_shell_entropy': 0.0,
            'mean_shell_sharpness': 0.0,
            'mean_envelope_density': 0.0,
            'dominant_interface_class': 'none',
            'active_summary': {},
        }

    def _mean(key: str, rows: list[dict[str, Any]] | None = None) -> float:
        seq = trace if rows is None else rows
        if not seq:
            return 0.0
        return float(np.mean([float(row.get(key, 0.0)) for row in seq]))

    def _count(key: str, rows: list[dict[str, Any]] | None = None) -> dict[str, int]:
        seq = trace if rows is None else rows
        counts: dict[str, int] = {}
        for row in seq:
            label = str(row.get(key, 'unknown'))
            counts[label] = counts.get(label, 0) + 1
        return counts

    active_rows = [row for row in trace if bool(row.get('stimulus_active', False))]
    class_counts = _count('interface_class')
    dominant = max(class_counts.items(), key=lambda kv: kv[1])[0]
    active_counts = _count('interface_class', active_rows) if active_rows else {}
    active_dominant = max(active_counts.items(), key=lambda kv: kv[1])[0] if active_counts else 'none'

    return {
        'num_samples': int(len(trace)),
        'mean_discrete_centroid': _mean('discrete_centroid'),
        'mean_smoothed_centroid': _mean('smoothed_centroid'),
        'mean_cross_shell_drift': _mean('cross_shell_drift'),
        'mean_alignment_gap': _mean('alignment_gap'),
        'mean_shell_entropy': _mean('shell_entropy'),
        'mean_shell_sharpness': _mean('shell_sharpness'),
        'mean_envelope_density': _mean('envelope_density'),
        'dominant_interface_class': dominant,
        'active_summary': {
            'num_samples': int(len(active_rows)),
            'dominant_interface_class': active_dominant,
            'mean_discrete_centroid': _mean('discrete_centroid', active_rows),
            'mean_smoothed_centroid': _mean('smoothed_centroid', active_rows),
            'mean_cross_shell_drift': _mean('cross_shell_drift', active_rows),
            'mean_alignment_gap': _mean('alignment_gap', active_rows),
            'mean_shell_entropy': _mean('shell_entropy', active_rows),
            'mean_shell_sharpness': _mean('shell_sharpness', active_rows),
            'mean_envelope_density': _mean('envelope_density', active_rows),
        },
    }
