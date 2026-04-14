from __future__ import annotations

import json
import sys
from pathlib import Path
from statistics import mean
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
for candidate in (ROOT, ROOT / 'src'):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from scripts.run_stage1_negative_branch_margin_hardening_v189 import (  # noqa: E402
    TARGET_CASE,
    TARGET_INTERVENTION,
    SEEDS,
    _active_summary,
    _ensure_cut_protocol,
    _harden_readout_trace,
    _load_json,
)

BOOST_GRID = [0.0, 0.005, 0.01, 0.015, 0.02, 0.04, 0.06, 0.08]
OUTDIR = ROOT / 'outputs' / 'stage1_negative_branch_boundary_repair_v190'
OUT_REPORT = OUTDIR / 'stage1_negative_branch_boundary_repair_report_v190.json'
OUT_SUMMARY = OUTDIR / 'stage1_negative_branch_boundary_repair_summary_v190.json'


def build_report() -> dict[str, Any]:
    seed_rows: list[dict[str, Any]] = []
    rescue_thresholds: dict[str, float | None] = {}
    for seed in SEEDS:
        root = _ensure_cut_protocol(seed)
        process_trace = _load_json(root / TARGET_CASE / 'motion_state_trace.json')
        readout_trace = _load_json(root / TARGET_CASE / 'readout_trace.json')
        original = _active_summary(process_trace, readout_trace)
        grid_rows = []
        rescued_at = None
        for boost in BOOST_GRID:
            hardened_trace = _harden_readout_trace(process_trace, readout_trace, boost)
            hardened = _active_summary(process_trace, hardened_trace)
            row = {
                'boost': boost,
                'dominant_readout_label': hardened['dominant_readout_label'],
                'rotation_votes': hardened['rotation_votes'],
                'translation_votes': hardened['translation_votes'],
                'mean_classification_margin': hardened['mean_classification_margin'],
                'mean_shell_virtualization': hardened['mean_shell_virtualization'],
                'classification_margin_gain': round(hardened['mean_classification_margin'] - original['mean_classification_margin'], 6),
                'shell_virtualization_gain': round(hardened['mean_shell_virtualization'] - original['mean_shell_virtualization'], 6),
                'rescues_rotation_label': original['dominant_readout_label'] != 'rotation' and hardened['dominant_readout_label'] == 'rotation',
            }
            if rescued_at is None and row['rescues_rotation_label']:
                rescued_at = boost
            grid_rows.append(row)
        rescue_thresholds[str(seed)] = rescued_at
        seed_rows.append({
            'seed': seed,
            'case': TARGET_CASE,
            'intervention': TARGET_INTERVENTION,
            'original_cut': original,
            'grid_rows': grid_rows,
            'minimal_rescue_boost': rescued_at,
        })

    mean_margin_gain_at_rescue = mean(
        next((r['classification_margin_gain'] for r in s['grid_rows'] if r['boost'] == s['minimal_rescue_boost']), 0.0)
        for s in seed_rows if s['minimal_rescue_boost'] is not None
    ) if any(s['minimal_rescue_boost'] is not None for s in seed_rows) else 0.0

    summary = {
        'suite': 'stage1_negative_branch_boundary_repair_v190',
        'target_case': TARGET_CASE,
        'target_intervention': TARGET_INTERVENTION,
        'boost_grid': BOOST_GRID,
        'seedwise_original_labels': {str(s['seed']): s['original_cut']['dominant_readout_label'] for s in seed_rows},
        'seedwise_minimal_rescue_boost': rescue_thresholds,
        'mean_margin_gain_at_rescue': round(mean_margin_gain_at_rescue, 6),
        'readout_side_repair_succeeds_without_shell_change': all(
            next((r['shell_virtualization_gain'] for r in s['grid_rows'] if r['boost'] == s['minimal_rescue_boost']), 0.0) == 0.0
            for s in seed_rows if s['minimal_rescue_boost'] is not None
        ),
        'stage_stop_rule': (
            'If negative-branch rescue can be achieved by a small readout-side classification-boundary hardening '
            'without increasing shell_virtualization, do not modify bottom structure in this phase. '
            'Close the phase and promote boundary repair as the current engineering target.'
        ),
        'engineering_statement': (
            'The negative branch can be rescued at the readout boundary before touching bottom structure. '
            'This gives the current phase a finite endpoint: repair classification-boundary softness first, '
            'then stop and re-evaluate before any lower-layer redesign.'
        ),
    }
    return {'suite': summary['suite'], 'summary': summary, 'seed_rows': seed_rows}


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    report = build_report()
    OUT_REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    OUT_SUMMARY.write_text(json.dumps(report['summary'], ensure_ascii=False, indent=2) + '\n')
    print(OUT_REPORT)
    print(OUT_SUMMARY)


if __name__ == '__main__':
    main()
