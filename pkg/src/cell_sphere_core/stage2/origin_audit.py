from __future__ import annotations

from dataclasses import dataclass
from typing import Any
import json
from pathlib import Path


@dataclass(frozen=True)
class OriginAwareAuditRow:
    scale: int
    seed: str
    case: str
    origin_shift_norm: float
    process_changed: bool
    readout_changed: bool
    interface_changed: bool
    translation_channel_delta: float
    rotation_channel_delta: float
    alignment_gap_delta: float
    shell_entropy_delta: float
    chart_information_gap_delta: float
    confidence_delta: float
    classification: str
    severity_score: float
    rationale: str

    def to_dict(self) -> dict[str, Any]:
        return {
            'scale': int(self.scale),
            'seed': self.seed,
            'case': self.case,
            'origin_shift_norm': float(self.origin_shift_norm),
            'process_changed': bool(self.process_changed),
            'readout_changed': bool(self.readout_changed),
            'interface_changed': bool(self.interface_changed),
            'translation_channel_delta': float(self.translation_channel_delta),
            'rotation_channel_delta': float(self.rotation_channel_delta),
            'alignment_gap_delta': float(self.alignment_gap_delta),
            'shell_entropy_delta': float(self.shell_entropy_delta),
            'chart_information_gap_delta': float(self.chart_information_gap_delta),
            'confidence_delta': float(self.confidence_delta),
            'classification': self.classification,
            'severity_score': float(self.severity_score),
            'rationale': self.rationale,
        }


def load_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding='utf-8'))


def _severity(process_changed: bool, readout_changed: bool, interface_changed: bool, alignment_gap_delta: float, translation_channel_delta: float, rotation_channel_delta: float, origin_shift_norm: float) -> float:
    score = 0.0
    score += 0.35 if process_changed else 0.0
    score += 0.35 if readout_changed else 0.0
    score += 0.15 if interface_changed else 0.0
    score += min(abs(alignment_gap_delta) / 0.40, 1.0) * 0.10
    score += min((abs(translation_channel_delta) + abs(rotation_channel_delta)) / 0.20, 1.0) * 0.04
    score += min(origin_shift_norm / 0.03, 1.0) * 0.01
    return float(min(score, 1.0))


def classify_origin_effect(*, origin_shift_norm: float, process_changed: bool, readout_changed: bool, interface_changed: bool, alignment_gap_delta: float, chart_information_gap_delta: float, confidence_delta: float) -> tuple[str, str]:
    class_flips = int(process_changed) + int(readout_changed) + int(interface_changed)
    stable_center_family = abs(chart_information_gap_delta) < 1e-9 and abs(confidence_delta) < 1e-9
    large_repr_shift = abs(alignment_gap_delta) >= 0.08 or class_flips >= 1
    if stable_center_family and large_repr_shift:
        return ('representation_rewrite_dominant', 'origin family remains effectively stable while process/readout/interface representation shifts or alignment gap changes significantly')
    if stable_center_family and not large_repr_shift:
        return ('stable_under_origin_change', 'origin family and upper representation both remain stable under the origin-mode switch')
    if (not stable_center_family) and large_repr_shift:
        return ('mixed_center_drift_and_representation_rewrite', 'both origin-family drift and representation-level reorganization appear in the dual-origin comparison')
    return ('center_family_drift_dominant', 'origin-family metrics move while upper representation remains comparatively stable')


def fuse_origin_reports(v155_summary: list[dict[str, Any]], v156_summary: dict[str, Any]) -> list[OriginAwareAuditRow]:
    fam_index: dict[tuple[int, str, str], dict[str, Any]] = {}
    for row in v156_summary.get('highlights', []):
        fam_index[(int(row['scale']), str(row['seed']), str(row['case']))] = row
    rows: list[OriginAwareAuditRow] = []
    for row in v155_summary:
        key = (int(row['scale']), str(row['seed']), str(row['case']))
        fam = fam_index.get(key, {})
        classification, rationale = classify_origin_effect(
            origin_shift_norm=float(row.get('origin_shift_norm', 0.0)),
            process_changed=bool(row.get('process_changed', False)),
            readout_changed=bool(row.get('readout_changed', False)),
            interface_changed=bool(row.get('interface_changed', False)),
            alignment_gap_delta=float(row.get('alignment_gap_delta', 0.0)),
            chart_information_gap_delta=float(fam.get('chart_information_gap_delta', 0.0)),
            confidence_delta=float(fam.get('confidence_delta', 0.0)),
        )
        severity = _severity(
            bool(row.get('process_changed', False)),
            bool(row.get('readout_changed', False)),
            bool(row.get('interface_changed', False)),
            float(row.get('alignment_gap_delta', 0.0)),
            float(row.get('translation_channel_delta', 0.0)),
            float(row.get('rotation_channel_delta', 0.0)),
            float(row.get('origin_shift_norm', 0.0)),
        )
        rows.append(OriginAwareAuditRow(
            scale=int(row['scale']), seed=str(row['seed']), case=str(row['case']),
            origin_shift_norm=float(row.get('origin_shift_norm', 0.0)),
            process_changed=bool(row.get('process_changed', False)),
            readout_changed=bool(row.get('readout_changed', False)),
            interface_changed=bool(row.get('interface_changed', False)),
            translation_channel_delta=float(row.get('translation_channel_delta', 0.0)),
            rotation_channel_delta=float(row.get('rotation_channel_delta', 0.0)),
            alignment_gap_delta=float(row.get('alignment_gap_delta', 0.0)),
            shell_entropy_delta=float(row.get('shell_entropy_delta', 0.0)),
            chart_information_gap_delta=float(fam.get('chart_information_gap_delta', 0.0)),
            confidence_delta=float(fam.get('confidence_delta', 0.0)),
            classification=classification, severity_score=severity, rationale=rationale,
        ))
    rows.sort(key=lambda r: (r.scale, r.seed, r.case))
    return rows


def summarize_origin_aware_audit(rows: list[OriginAwareAuditRow]) -> dict[str, Any]:
    counts: dict[str, int] = {}
    max_row = None
    for row in rows:
        counts[row.classification] = counts.get(row.classification, 0) + 1
        if max_row is None or row.severity_score > max_row.severity_score:
            max_row = row
    return {
        'num_rows': len(rows),
        'classification_counts': counts,
        'max_severity_case': None if max_row is None else {
            'scale': max_row.scale,
            'seed': max_row.seed,
            'case': max_row.case,
            'classification': max_row.classification,
            'severity_score': max_row.severity_score,
        },
    }
