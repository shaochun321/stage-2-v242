from __future__ import annotations

from dataclasses import dataclass
from typing import Any
import json
from pathlib import Path
import numpy as np


@dataclass(frozen=True)
class OriginState:
    mode: str
    center: list[float]
    spread: float
    confidence: float
    memory_lambda: float
    physical_center: list[float]
    chart_center: list[float]
    information_center: list[float]
    observability_center: list[float]
    chart_information_gap: float
    physical_information_gap: float

    def to_dict(self) -> dict[str, Any]:
        return {
            "mode": self.mode,
            "center": [float(v) for v in self.center],
            "spread": float(self.spread),
            "confidence": float(self.confidence),
            "memory_lambda": float(self.memory_lambda),
            "physical_center": [float(v) for v in self.physical_center],
            "chart_center": [float(v) for v in self.chart_center],
            "information_center": [float(v) for v in self.information_center],
            "observability_center": [float(v) for v in self.observability_center],
            "chart_information_gap": float(self.chart_information_gap),
            "physical_information_gap": float(self.physical_information_gap),
        }


def load_sensor_nodes_jsonl(path: str | Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with Path(path).open('r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def _soft_membership(radius: np.ndarray, shell_centers: np.ndarray, shell_width: float) -> np.ndarray:
    logits = -0.5 * ((radius[:, None] - shell_centers[None, :]) / max(shell_width, 1e-6)) ** 2
    logits -= np.max(logits, axis=1, keepdims=True)
    weights = np.exp(logits)
    denom = np.maximum(np.sum(weights, axis=1, keepdims=True), 1e-12)
    return weights / denom


def _extract_layer_centers(frame: dict[str, Any]) -> np.ndarray:
    vals = [float(layer.get('rest_mean_radius', 0.0)) for layer in frame.get('layers', [])]
    if not vals:
        return np.zeros(1, dtype=np.float64)
    return np.asarray(vals, dtype=np.float64)


def _node_arrays(frame: dict[str, Any]) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    pos = []
    vel = []
    force = []
    salience = []
    for layer in frame.get('layers', []):
        for node in layer.get('nodes', []):
            pos.append(node.get('pos_abs', [0.0, 0.0, 0.0]))
            vel.append(float(node.get('v_r', 0.0)))
            force.append(float(node.get('force_density', 0.0)))
            salience.append(abs(float(node.get('v_r', 0.0))) + 0.35 * abs(float(node.get('u_r', 0.0))) + 0.25 * float(node.get('force_density', 0.0)) + 0.10 * abs(float(node.get('gate_signal', 0.0))))
    if not pos:
        return np.zeros((0, 3)), np.zeros(0), np.zeros(0), np.zeros(0)
    return np.asarray(pos, dtype=np.float64), np.asarray(vel, dtype=np.float64), np.asarray(force, dtype=np.float64), np.asarray(salience, dtype=np.float64)


def compute_origin_state(frame: dict[str, Any], *, previous_center: np.ndarray | None = None, memory_lambda: float = 0.22, shell_width_factor: float = 0.65) -> OriginState:
    ref = frame.get('reference_frame', {})
    mode = str(ref.get('origin_type', 'unknown'))
    chart_center = np.asarray(ref.get('origin', [0.0, 0.0, 0.0]), dtype=np.float64)
    pos, vel_r, force, salience = _node_arrays(frame)
    if pos.size == 0:
        zero = [0.0, 0.0, 0.0]
        return OriginState(mode=mode, center=zero, spread=0.0, confidence=0.0, memory_lambda=memory_lambda, physical_center=zero, chart_center=zero, information_center=zero, observability_center=zero, chart_information_gap=0.0, physical_information_gap=0.0)
    physical_center = np.mean(pos, axis=0)
    weights = salience + 1e-6
    information_center = np.sum(pos * weights[:, None], axis=0) / np.sum(weights)
    if previous_center is None:
        observability_center = information_center
    else:
        observability_center = (1.0 - memory_lambda) * previous_center + memory_lambda * information_center
    radius = np.linalg.norm(pos - observability_center[None, :], axis=1)
    layer_centers = _extract_layer_centers(frame)
    width = max(float(np.mean(np.diff(layer_centers))) if layer_centers.size > 1 else float(np.mean(layer_centers) if layer_centers.size else 1.0), 1e-6) * shell_width_factor
    soft = _soft_membership(radius, layer_centers, width) if layer_centers.size else np.zeros((len(radius), 1))
    shell_mass = np.sum(soft * weights[:, None], axis=0)
    norm_mass = shell_mass / max(float(np.sum(shell_mass)), 1e-12)
    shell_entropy = float(-np.sum(norm_mass[norm_mass > 1e-12] * np.log(norm_mass[norm_mass > 1e-12])) / np.log(len(norm_mass))) if len(norm_mass) > 1 else 0.0
    spread = float(np.sqrt(np.sum(weights * (radius ** 2)) / np.sum(weights)))
    chart_information_gap = float(np.linalg.norm(chart_center - information_center))
    physical_information_gap = float(np.linalg.norm(physical_center - information_center))
    confidence = float(np.clip((1.0 - min(shell_entropy, 1.0)) * np.exp(-0.75 * chart_information_gap), 0.0, 1.0))
    return OriginState(
        mode=mode,
        center=observability_center.tolist(),
        spread=spread,
        confidence=confidence,
        memory_lambda=memory_lambda,
        physical_center=physical_center.tolist(),
        chart_center=chart_center.tolist(),
        information_center=information_center.tolist(),
        observability_center=observability_center.tolist(),
        chart_information_gap=chart_information_gap,
        physical_information_gap=physical_information_gap,
    )


def build_origin_family_trace(sensor_nodes_trace: list[dict[str, Any]], *, memory_lambda: float = 0.22) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    prev: np.ndarray | None = None
    for frame in sensor_nodes_trace:
        state = compute_origin_state(frame, previous_center=prev, memory_lambda=memory_lambda)
        prev = np.asarray(state.center, dtype=np.float64)
        rows.append({
            'time': float(frame.get('time', 0.0)),
            'stimulus': frame.get('stimulus', {}),
            **state.to_dict(),
        })
    return rows


def summarize_origin_family_trace(trace: list[dict[str, Any]]) -> dict[str, Any]:
    if not trace:
        return {'num_samples': 0, 'mean_confidence': 0.0, 'mean_spread': 0.0, 'mean_chart_information_gap': 0.0, 'mean_physical_information_gap': 0.0, 'mean_center_radius': 0.0}
    def _mean(key: str) -> float:
        return float(np.mean([float(row.get(key, 0.0)) for row in trace]))
    center_radius = [float(np.linalg.norm(np.asarray(row.get('center', [0.0,0.0,0.0]), dtype=np.float64))) for row in trace]
    return {
        'num_samples': int(len(trace)),
        'mean_confidence': _mean('confidence'),
        'mean_spread': _mean('spread'),
        'mean_chart_information_gap': _mean('chart_information_gap'),
        'mean_physical_information_gap': _mean('physical_information_gap'),
        'mean_center_radius': float(np.mean(center_radius)),
    }


def compare_origin_family_summaries(base: dict[str, Any], alt: dict[str, Any]) -> dict[str, Any]:
    return {
        'confidence_delta': float(alt.get('mean_confidence', 0.0) - base.get('mean_confidence', 0.0)),
        'spread_delta': float(alt.get('mean_spread', 0.0) - base.get('mean_spread', 0.0)),
        'chart_information_gap_delta': float(alt.get('mean_chart_information_gap', 0.0) - base.get('mean_chart_information_gap', 0.0)),
        'physical_information_gap_delta': float(alt.get('mean_physical_information_gap', 0.0) - base.get('mean_physical_information_gap', 0.0)),
        'center_radius_delta': float(alt.get('mean_center_radius', 0.0) - base.get('mean_center_radius', 0.0)),
    }
