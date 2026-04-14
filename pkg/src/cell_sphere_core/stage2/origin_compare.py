from __future__ import annotations

from dataclasses import dataclass
from typing import Any
import json
from pathlib import Path
import numpy as np


@dataclass(frozen=True)
class OriginModeSnapshot:
    origin_mode: str
    num_samples: int
    mean_origin: list[float]
    mean_origin_radius: float
    process_motion_class: str
    readout_class: str
    interface_class: str
    mean_translation_channel: float
    mean_rotation_channel: float
    mean_static_channel: float
    mean_discrete_centroid: float
    mean_smoothed_centroid: float
    mean_cross_shell_drift: float
    mean_alignment_gap: float
    mean_shell_entropy: float
    mean_envelope_density: float

    def to_dict(self) -> dict[str, Any]:
        return {
            "origin_mode": self.origin_mode,
            "num_samples": int(self.num_samples),
            "mean_origin": [float(v) for v in self.mean_origin],
            "mean_origin_radius": float(self.mean_origin_radius),
            "process_motion_class": self.process_motion_class,
            "readout_class": self.readout_class,
            "interface_class": self.interface_class,
            "mean_translation_channel": float(self.mean_translation_channel),
            "mean_rotation_channel": float(self.mean_rotation_channel),
            "mean_static_channel": float(self.mean_static_channel),
            "mean_discrete_centroid": float(self.mean_discrete_centroid),
            "mean_smoothed_centroid": float(self.mean_smoothed_centroid),
            "mean_cross_shell_drift": float(self.mean_cross_shell_drift),
            "mean_alignment_gap": float(self.mean_alignment_gap),
            "mean_shell_entropy": float(self.mean_shell_entropy),
            "mean_envelope_density": float(self.mean_envelope_density),
        }


def _dominant(rows: list[dict[str, Any]], key: str, fallback: str = "unknown") -> str:
    counts: dict[str, int] = {}
    for row in rows:
        label = str(row.get(key, fallback))
        counts[label] = counts.get(label, 0) + 1
    if not counts:
        return fallback
    return max(counts.items(), key=lambda kv: kv[1])[0]


def _active_rows(process_trace: list[dict[str, Any]], *aligned: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], ...]:
    if not process_trace:
        return (process_trace, *aligned)
    idx = [i for i, row in enumerate(process_trace) if bool(row.get("stimulus_active", False))]
    if not idx:
        return (process_trace, *aligned)
    outs = [[seq[i] for i in idx] for seq in (process_trace, *aligned)]
    return tuple(outs)


def summarize_origin_mode_run(sensor_trace: list[dict[str, Any]], process_trace: list[dict[str, Any]], readout_trace: list[dict[str, Any]], interface_trace: list[dict[str, Any]], envelope_trace: list[dict[str, Any]], *, origin_mode: str) -> OriginModeSnapshot:
    process_rows, readout_rows, interface_rows, envelope_rows = _active_rows(process_trace, readout_trace, interface_trace, envelope_trace)
    sensor_rows = sensor_trace
    if process_rows is not process_trace and len(sensor_trace) == len(process_trace):
        active_idx = [i for i, row in enumerate(process_trace) if bool(row.get("stimulus_active", False))]
        sensor_rows = [sensor_trace[i] for i in active_idx]
    origins = np.asarray([row.get("reference_frame", {}).get("origin", [0.0, 0.0, 0.0]) for row in sensor_rows], dtype=np.float64)
    mean_origin = np.mean(origins, axis=0) if origins.size else np.zeros(3, dtype=np.float64)
    mean_origin_radius = float(np.linalg.norm(mean_origin))

    def mean_trace(rows: list[dict[str, Any]], key: str) -> float:
        if not rows:
            return 0.0
        return float(np.mean([float(row.get(key, 0.0)) for row in rows]))

    return OriginModeSnapshot(
        origin_mode=origin_mode,
        num_samples=int(len(sensor_rows)),
        mean_origin=mean_origin.tolist(),
        mean_origin_radius=mean_origin_radius,
        process_motion_class=_dominant(process_rows, "motion_class"),
        readout_class=_dominant(readout_rows, "readout_class"),
        interface_class=_dominant(interface_rows, "interface_class"),
        mean_translation_channel=mean_trace(readout_rows, "translation_channel"),
        mean_rotation_channel=mean_trace(readout_rows, "rotation_channel"),
        mean_static_channel=mean_trace(readout_rows, "static_channel"),
        mean_discrete_centroid=mean_trace(envelope_rows, "discrete_centroid"),
        mean_smoothed_centroid=mean_trace(envelope_rows, "smoothed_centroid"),
        mean_cross_shell_drift=mean_trace(envelope_rows, "cross_shell_drift"),
        mean_alignment_gap=mean_trace(envelope_rows, "alignment_gap"),
        mean_shell_entropy=mean_trace(envelope_rows, "shell_entropy"),
        mean_envelope_density=mean_trace(envelope_rows, "envelope_density"),
    )


def compare_origin_mode_snapshots(base: OriginModeSnapshot, alt: OriginModeSnapshot) -> dict[str, Any]:
    base_origin = np.asarray(base.mean_origin, dtype=np.float64)
    alt_origin = np.asarray(alt.mean_origin, dtype=np.float64)
    return {
        "base_origin_mode": base.origin_mode,
        "alt_origin_mode": alt.origin_mode,
        "origin_shift_norm": float(np.linalg.norm(alt_origin - base_origin)),
        "process_motion_class_changed": bool(base.process_motion_class != alt.process_motion_class),
        "readout_class_changed": bool(base.readout_class != alt.readout_class),
        "interface_class_changed": bool(base.interface_class != alt.interface_class),
        "translation_channel_delta": float(alt.mean_translation_channel - base.mean_translation_channel),
        "rotation_channel_delta": float(alt.mean_rotation_channel - base.mean_rotation_channel),
        "static_channel_delta": float(alt.mean_static_channel - base.mean_static_channel),
        "discrete_centroid_delta": float(alt.mean_discrete_centroid - base.mean_discrete_centroid),
        "smoothed_centroid_delta": float(alt.mean_smoothed_centroid - base.mean_smoothed_centroid),
        "cross_shell_drift_delta": float(alt.mean_cross_shell_drift - base.mean_cross_shell_drift),
        "alignment_gap_delta": float(alt.mean_alignment_gap - base.mean_alignment_gap),
        "shell_entropy_delta": float(alt.mean_shell_entropy - base.mean_shell_entropy),
        "envelope_density_delta": float(alt.mean_envelope_density - base.mean_envelope_density),
    }


def load_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))
