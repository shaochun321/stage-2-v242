from __future__ import annotations

import json
import sys
from dataclasses import replace
from pathlib import Path
from typing import Any, Dict, Iterable

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / 'src') not in sys.path:
    sys.path.insert(0, str(ROOT / 'src'))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cell_sphere_core.analysis.quantitative_activation import (
    _component_delta,
    _interface_component_fns,
    _process_primitive_fns,
    _readout_component_fns,
    _sensor_primitive_fns,
)
from scripts.run_process_calculator_protocol import _run_case, build_case_configs, parse_args

OUTDIR = ROOT / 'outputs' / 'stage1_controlled_split_multiseed_v184'
RUN_CASES = ('rotation_z_pos', 'rotation_z_neg')
SEEDS = (7, 8)
INTERVENTIONS: Dict[str, Dict[str, float]] = {
    'preload_background_cut': {
        'floating_support_center_k_multiplier': 0.85,
        'floating_support_radial_k_multiplier': 0.85,
        'vestibular_rotation_tangential_gain_multiplier': 1.0,
    },
    'vestibular_rotation_tangential_gain_cut': {
        'floating_support_center_k_multiplier': 1.0,
        'floating_support_radial_k_multiplier': 1.0,
        'vestibular_rotation_tangential_gain_multiplier': 0.0,
    },
    'combined_background_and_vestibular_cut': {
        'floating_support_center_k_multiplier': 0.85,
        'floating_support_radial_k_multiplier': 0.85,
        'vestibular_rotation_tangential_gain_multiplier': 0.0,
    },
}


def _load(path: Path):
    return json.loads(path.read_text())


def _round_nested(obj):
    if isinstance(obj, dict):
        return {k: _round_nested(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_round_nested(v) for v in obj]
    if isinstance(obj, float):
        return round(obj, 6)
    return obj


def _seed_root(seed: int, name: str) -> Path:
    suffix = f'seed{seed}' if name == 'baseline' else f'{name}_seed{seed}'
    return ROOT / 'outputs' / f'stage1_controlled_split_v184_{suffix}'


def _case_vectors(case_dir: Path) -> Dict[str, Dict[str, float]]:
    sensor_trace = _load(case_dir / 'sensor_trace.json')
    motion_trace = _load(case_dir / 'motion_state_trace.json')
    readout_trace = _load(case_dir / 'readout_trace.json')
    interface_trace = _load(case_dir / 'interface_network_trace.json')
    active_idx = [i for i, row in enumerate(motion_trace) if row.get('stimulus_active', False)]
    inactive_idx = [i for i in range(len(motion_trace)) if i not in active_idx]
    return {
        'sensor': {name: _component_delta(sensor_trace, active_idx, inactive_idx, fn) for name, fn in _sensor_primitive_fns().items()},
        'process': {name: _component_delta(motion_trace, active_idx, inactive_idx, fn) for name, fn in _process_primitive_fns().items()},
        'readout': {name: _component_delta(readout_trace, active_idx, inactive_idx, fn) for name, fn in _readout_component_fns().items()},
        'interface': {name: _component_delta(interface_trace, active_idx, inactive_idx, fn) for name, fn in _interface_component_fns().items()},
    }


def _current_case_classes(case_dir: Path) -> Dict[str, Any]:
    motion_trace = _load(case_dir / 'motion_state_trace.json')
    readout_trace = _load(case_dir / 'readout_trace.json')
    calc_report = _load(case_dir.parent / 'process_calculator_protocol_report.json')
    case_name = case_dir.name
    active = [i for i, row in enumerate(motion_trace) if row.get('stimulus_active', False)]

    def mode_counts(rows, key):
        counts: Dict[str, int] = {}
        for i in active:
            label = str(rows[i].get(key, 'unknown'))
            counts[label] = counts.get(label, 0) + 1
        return counts

    pcs = calc_report['cases'][case_name]['process_calculator_summary']
    active_summary = pcs.get('active_summary', {})
    return {
        'process_active_counts': mode_counts(motion_trace, 'motion_class'),
        'readout_active_counts': mode_counts(readout_trace, 'readout_class'),
        'active_interface_mode': active_summary.get('dominant_mode', 'unknown'),
        'active_interface_mode_counts': active_summary.get('mode_counts', {}),
    }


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


def _ensure_protocol(seed: int, name: str, spec: Dict[str, float] | None = None) -> Path:
    root = _seed_root(seed, name)
    if (root / 'process_calculator_protocol_report.json').exists():
        return root
    args = _make_args(root, seed)
    case_configs = build_case_configs(args)
    root.mkdir(parents=True, exist_ok=True)
    report: Dict[str, Any] = {
        'suite': f'stage1_controlled_split_v184_{name}_seed{seed}',
        'config': vars(args),
        'case_order': list(RUN_CASES),
        'seed': seed,
    }
    if spec is not None:
        report['intervention'] = {'name': name, **spec}
    report['cases'] = {}
    for case_name in RUN_CASES:
        cfg = case_configs[case_name]
        if spec is not None:
            cfg = replace(
                cfg,
                floating_support_center_k=cfg.floating_support_center_k * spec['floating_support_center_k_multiplier'],
                floating_support_radial_k=cfg.floating_support_radial_k * spec['floating_support_radial_k_multiplier'],
                vestibular_rotation_tangential_gain=cfg.vestibular_rotation_tangential_gain * spec['vestibular_rotation_tangential_gain_multiplier'],
            )
        report['cases'][case_name] = _run_case(root, case_name, cfg, window_size=args.window_size, stride=args.stride)
    (root / 'process_calculator_protocol_report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    return root


def _summarize_seed(seed: int) -> Dict[str, Any]:
    baseline_root = _ensure_protocol(seed, 'baseline')
    rows = []
    for name, spec in INTERVENTIONS.items():
        idir = _ensure_protocol(seed, name, spec)
        tangential_reductions = []
        mode_deltas = []
        shell_deltas = []
        proto_deltas = []
        readout_nonrotation_cases = 0
        interface_nonrotation_cases = 0
        cases = []
        for case_name in RUN_CASES:
            base = _case_vectors(baseline_root / case_name)
            inter = _case_vectors(idir / case_name)
            delta = {
                'sensor': {k: base['sensor'][k] - inter['sensor'][k] for k in base['sensor']},
                'process': {k: base['process'][k] - inter['process'][k] for k in base['process']},
                'readout': {k: base['readout'][k] - inter['readout'][k] for k in base['readout']},
                'interface': {k: base['interface'][k] - inter['interface'][k] for k in base['interface']},
            }
            tangential_reductions.append(delta['sensor']['tangential_motion'])
            mode_deltas.append(delta['process']['mode_contrast'])
            shell_deltas.append(delta['readout']['shell_virtualization'])
            proto_deltas.append(delta['interface']['protocol_transport'])
            cls = _current_case_classes(idir / case_name)
            if cls['readout_active_counts'].get('rotation', 0) < 5:
                readout_nonrotation_cases += 1
            if cls['active_interface_mode'] != 'rotation_like':
                interface_nonrotation_cases += 1
            cases.append({'case': case_name, 'delta': _round_nested(delta), 'classes': cls})
        avg = {
            'sensor_tangential_motion_reduction': sum(tangential_reductions) / len(tangential_reductions),
            'process_mode_contrast_drop': sum(mode_deltas) / len(mode_deltas),
            'readout_shell_virtualization_drop': sum(shell_deltas) / len(shell_deltas),
            'interface_protocol_transport_drop': sum(proto_deltas) / len(proto_deltas),
            'readout_nonrotation_cases': readout_nonrotation_cases,
            'interface_nonrotation_cases': interface_nonrotation_cases,
        }
        rows.append({'intervention': name, 'average_dynamic_delta': _round_nested(avg), 'cases': cases})
    ranked = sorted(rows, key=lambda x: (x['average_dynamic_delta']['readout_shell_virtualization_drop'], x['average_dynamic_delta']['interface_protocol_transport_drop']), reverse=True)
    direct = {r['intervention']: r for r in rows if r['intervention'] != 'combined_background_and_vestibular_cut'}
    best_direct = max(direct.values(), key=lambda x: (x['average_dynamic_delta']['readout_shell_virtualization_drop'], x['average_dynamic_delta']['interface_protocol_transport_drop']))['intervention']
    return {
        'seed': seed,
        'baseline_protocol': str((baseline_root / 'process_calculator_protocol_report.json').relative_to(ROOT)),
        'interventions': rows,
        'ranked_interventions': [r['intervention'] for r in ranked],
        'best_direct_driver': best_direct,
    }


def _mean(values: Iterable[float]) -> float:
    vals = list(values)
    return sum(vals) / len(vals) if vals else 0.0


def main() -> None:
    per_seed = [_summarize_seed(seed) for seed in SEEDS]
    seed_map = {row['seed']: row for row in per_seed}
    agg_rows = []
    for name in INTERVENTIONS:
        shell_vals = [seed_map[s]['interventions'][[r['intervention'] for r in seed_map[s]['interventions']].index(name)]['average_dynamic_delta']['readout_shell_virtualization_drop'] for s in SEEDS]
        proto_vals = [seed_map[s]['interventions'][[r['intervention'] for r in seed_map[s]['interventions']].index(name)]['average_dynamic_delta']['interface_protocol_transport_drop'] for s in SEEDS]
        rr = [seed_map[s]['interventions'][[r['intervention'] for r in seed_map[s]['interventions']].index(name)]['average_dynamic_delta']['readout_nonrotation_cases'] for s in SEEDS]
        ir = [seed_map[s]['interventions'][[r['intervention'] for r in seed_map[s]['interventions']].index(name)]['average_dynamic_delta']['interface_nonrotation_cases'] for s in SEEDS]
        agg_rows.append({
            'intervention': name,
            'mean_readout_shell_virtualization_drop': round(_mean(shell_vals), 6),
            'mean_interface_protocol_transport_drop': round(_mean(proto_vals), 6),
            'mean_readout_nonrotation_cases': round(_mean(rr), 6),
            'mean_interface_nonrotation_cases': round(_mean(ir), 6),
        })
    agg_rows.sort(key=lambda x: (x['mean_readout_shell_virtualization_drop'], x['mean_interface_protocol_transport_drop']), reverse=True)
    best_direct = max((r for r in agg_rows if r['intervention'] != 'combined_background_and_vestibular_cut'), key=lambda x: (x['mean_readout_shell_virtualization_drop'], x['mean_interface_protocol_transport_drop']))['intervention']
    summary = {
        'cases_total': len(RUN_CASES),
        'seeds': list(SEEDS),
        'seedwise_best_direct_driver': {str(row['seed']): row['best_direct_driver'] for row in per_seed},
        'consistent_direct_driver_across_seeds': len({row['best_direct_driver'] for row in per_seed}) == 1,
        'best_direct_driver_mean': best_direct,
        'interventions_mean': agg_rows,
        'statement': 'v184 extends the controlled floating split across two seeds to test whether downstream hardening is more directly driven by vestibular rotation tangential gain than by preload-like background support.',
    }
    report = {
        'suite': 'stage1_controlled_split_multiseed_v184',
        'summary': summary,
        'per_seed': per_seed,
    }
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / 'stage1_controlled_split_multiseed_report_v184.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    (OUTDIR / 'stage1_controlled_split_multiseed_summary_v184.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2))
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
