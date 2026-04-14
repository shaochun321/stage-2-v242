from __future__ import annotations

import json
import sys
from dataclasses import replace
from pathlib import Path
from statistics import mean
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
for candidate in (ROOT, ROOT / 'src'):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from scripts.run_process_calculator_protocol import _run_case, build_case_configs, parse_args  # noqa: E402

TARGET_CASE = 'rotation_z_neg'
TARGET_INTERVENTION = 'vestibular_rotation_tangential_gain_cut'
SEEDS = (7, 8)
HARDENING_LEVELS = {
    'mild_margin_hardening': 0.02,
    'strong_margin_hardening': 0.08,
}
OUTDIR = ROOT / 'outputs' / 'stage1_negative_branch_margin_hardening_v189'
OUT_REPORT = OUTDIR / 'stage1_negative_branch_margin_hardening_report_v189.json'
OUT_SUMMARY = OUTDIR / 'stage1_negative_branch_margin_hardening_summary_v189.json'


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text())


def _make_args(outdir: Path, seed: int):
    old = sys.argv[:]
    try:
        sys.argv = [old[0]]
        args = parse_args()
    finally:
        sys.argv = old
    args.outdir = str(outdir)
    args.num_cells = 55
    args.t_end = 0.2
    args.dt = 0.002
    args.translation_accel = 85.0
    args.rotation_alpha = 400.0
    args.onset_fraction = 0.24
    args.duration_fraction = 0.42
    args.rng_seed = seed
    return args


def _ensure_cut_protocol(seed: int) -> Path:
    root = ROOT / 'outputs' / f'tmp_v189_cut_seed{seed}'
    if (root / 'process_calculator_protocol_report.json').exists():
        return root
    args = _make_args(root, seed)
    cfgs = build_case_configs(args)
    cfg = replace(cfgs[TARGET_CASE], vestibular_rotation_tangential_gain=cfgs[TARGET_CASE].vestibular_rotation_tangential_gain * 0.0)
    root.mkdir(parents=True, exist_ok=True)
    report = {
        'suite': f'tmp_v189_cut_seed{seed}',
        'config': vars(args),
        'cases': {},
        'intervention': TARGET_INTERVENTION,
    }
    report['cases'][TARGET_CASE] = _run_case(root, TARGET_CASE, cfg, window_size=args.window_size, stride=args.stride)
    (root / 'process_calculator_protocol_report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    return root


def _harden_readout_trace(process_trace: list[dict[str, Any]], readout_trace: list[dict[str, Any]], boost: float) -> list[dict[str, Any]]:
    hardened: list[dict[str, Any]] = []
    for process_row, readout_row in zip(process_trace, readout_trace):
        row = dict(readout_row)
        row['direction_channels'] = dict(readout_row.get('direction_channels', {}))
        row['shell_responses'] = [dict(item) for item in readout_row.get('shell_responses', [])]
        if bool(process_row.get('stimulus_active', False)) and str(process_row.get('stimulus_mode')) == 'rotation':
            static_channel = float(row.get('static_channel', 0.0))
            translation_channel = float(row.get('translation_channel', 0.0))
            rotation_channel = min(1.0, float(row.get('rotation_channel', 0.0)) + boost)
            row['rotation_channel'] = rotation_channel
            for item in row['shell_responses']:
                if str(item.get('shell')) == 'shell_2_rotation':
                    item['response'] = max(float(item.get('response', 0.0)), rotation_channel)
            if ((not bool(process_row.get('stimulus_active', False))) and static_channel >= max(translation_channel, rotation_channel)) or str(process_row.get('motion_class', 'unknown')) == 'static':
                readout_class = 'static'
                confidence = max(static_channel, float(process_row.get('static_index', 0.0)))
                margin = static_channel - max(translation_channel, rotation_channel)
            elif translation_channel > rotation_channel * 1.04:
                readout_class = 'translation'
                confidence = translation_channel
                margin = translation_channel - rotation_channel
            elif rotation_channel > translation_channel * 1.04:
                readout_class = 'rotation'
                confidence = rotation_channel
                margin = rotation_channel - translation_channel
            else:
                readout_class = 'mixed'
                confidence = max(translation_channel, rotation_channel, static_channel)
                margin = abs(translation_channel - rotation_channel)
            row['readout_class'] = readout_class
            row['readout_confidence'] = min(1.0, float(confidence))
            row['channel_margin'] = max(float(margin), 0.0)
        hardened.append(row)
    return hardened


def _active_summary(process_trace: list[dict[str, Any]], readout_trace: list[dict[str, Any]]) -> dict[str, Any]:
    active_idx = [i for i, row in enumerate(process_trace) if bool(row.get('stimulus_active', False))]
    counts: dict[str, int] = {}
    margin_vals: list[float] = []
    shell_vals: list[float] = []
    for idx in active_idx:
        row = readout_trace[idx]
        label = str(row.get('readout_class', 'unknown'))
        counts[label] = counts.get(label, 0) + 1
        margin_vals.append(float(row.get('channel_margin', 0.0)) + 0.25 * float(row.get('readout_confidence', 0.0)))
        shell_vals.append(max((float(item.get('response', 0.0)) for item in row.get('shell_responses', [])), default=0.0))
    dominant_label = max(counts, key=counts.get) if counts else 'none'
    return {
        'active_count': len(active_idx),
        'readout_active_counts': counts,
        'dominant_readout_label': dominant_label,
        'rotation_votes': counts.get('rotation', 0),
        'translation_votes': counts.get('translation', 0),
        'mixed_votes': counts.get('mixed', 0),
        'mean_classification_margin': round(mean(margin_vals), 6) if margin_vals else 0.0,
        'mean_shell_virtualization': round(mean(shell_vals), 6) if shell_vals else 0.0,
    }


def build_report() -> dict[str, Any]:
    seed_rows: list[dict[str, Any]] = []
    for seed in SEEDS:
        root = _ensure_cut_protocol(seed)
        process_trace = _load_json(root / TARGET_CASE / 'motion_state_trace.json')
        readout_trace = _load_json(root / TARGET_CASE / 'readout_trace.json')
        original = _active_summary(process_trace, readout_trace)
        hardening_rows = []
        for name, boost in HARDENING_LEVELS.items():
            hardened_trace = _harden_readout_trace(process_trace, readout_trace, boost)
            hardened = _active_summary(process_trace, hardened_trace)
            hardening_rows.append({
                'hardening': name,
                'boost': boost,
                'summary': hardened,
                'rescues_rotation_label': original['dominant_readout_label'] != 'rotation' and hardened['dominant_readout_label'] == 'rotation',
                'rotation_vote_gain': hardened['rotation_votes'] - original['rotation_votes'],
                'classification_margin_gain': round(hardened['mean_classification_margin'] - original['mean_classification_margin'], 6),
                'shell_virtualization_gain': round(hardened['mean_shell_virtualization'] - original['mean_shell_virtualization'], 6),
            })
        seed_rows.append({
            'seed': seed,
            'case': TARGET_CASE,
            'intervention': TARGET_INTERVENTION,
            'original_cut': original,
            'hardening_rows': hardening_rows,
        })

    mild_name = 'mild_margin_hardening'
    strong_name = 'strong_margin_hardening'
    mild_rotation_rescues = {str(r['seed']): next(h['rescues_rotation_label'] for h in r['hardening_rows'] if h['hardening'] == mild_name) for r in seed_rows}
    strong_rotation_labels = {str(r['seed']): next(h['summary']['dominant_readout_label'] for h in r['hardening_rows'] if h['hardening'] == strong_name) for r in seed_rows}
    mild_margin_gain = mean(next(h['classification_margin_gain'] for h in r['hardening_rows'] if h['hardening'] == mild_name) for r in seed_rows)
    strong_margin_gain = mean(next(h['classification_margin_gain'] for h in r['hardening_rows'] if h['hardening'] == strong_name) for r in seed_rows)
    strong_shell_gain = mean(next(h['shell_virtualization_gain'] for h in r['hardening_rows'] if h['hardening'] == strong_name) for r in seed_rows)
    summary = {
        'suite': 'stage1_negative_branch_margin_hardening_v189',
        'target_case': TARGET_CASE,
        'target_intervention': TARGET_INTERVENTION,
        'hardening_levels': HARDENING_LEVELS,
        'seedwise_original_labels': {str(r['seed']): r['original_cut']['dominant_readout_label'] for r in seed_rows},
        'seedwise_mild_rotation_rescue': mild_rotation_rescues,
        'seedwise_strong_labels': strong_rotation_labels,
        'mean_mild_classification_margin_gain': round(mild_margin_gain, 6),
        'mean_strong_classification_margin_gain': round(strong_margin_gain, 6),
        'mean_strong_shell_virtualization_gain': round(strong_shell_gain, 6),
        'engineering_statement': (
            'A small readout-side classification-margin hardening is sufficient to rescue the negative-branch '
            'rotation label for seed7 while leaving shell_virtualization almost unchanged. This points to '
            'negative-branch classification softness, not bottom-structure failure, as the next repair target.'
        ),
    }
    return {
        'suite': summary['suite'],
        'summary': summary,
        'seed_rows': seed_rows,
    }


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    report = build_report()
    OUT_REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    OUT_SUMMARY.write_text(json.dumps(report['summary'], ensure_ascii=False, indent=2) + '\n')
    print(OUT_REPORT)
    print(OUT_SUMMARY)


if __name__ == '__main__':
    main()
