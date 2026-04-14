from __future__ import annotations

import json
import sys
from dataclasses import replace
from pathlib import Path
from typing import Any, Dict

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

OUTDIR = ROOT / 'outputs' / 'stage1_controlled_split_v183'
BASELINE_DIR = ROOT / 'outputs' / 'stage1_controlled_split_v183_baseline'
RUN_CASES = ('rotation_z_pos', 'rotation_z_neg')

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


def _make_args(outdir: Path):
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
    args.rng_seed = 7
    return args


def _ensure_baseline() -> None:
    if (BASELINE_DIR / 'process_calculator_protocol_report.json').exists():
        return
    args = _make_args(BASELINE_DIR)
    case_configs = build_case_configs(args)
    BASELINE_DIR.mkdir(parents=True, exist_ok=True)
    report: Dict[str, Any] = {'suite': 'stage1_controlled_split_v183_baseline', 'config': vars(args), 'case_order': list(RUN_CASES), 'cases': {}}
    for case_name in RUN_CASES:
        report['cases'][case_name] = _run_case(BASELINE_DIR, case_name, case_configs[case_name], window_size=args.window_size, stride=args.stride)
    (BASELINE_DIR / 'process_calculator_protocol_report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))


def _run_intervention(name: str, spec: Dict[str, float]) -> Path:
    idir = ROOT / 'outputs' / f'stage1_controlled_split_v183_{name}'
    if (idir / 'process_calculator_protocol_report.json').exists():
        return idir
    args = _make_args(idir)
    case_configs = build_case_configs(args)
    idir.mkdir(parents=True, exist_ok=True)
    report: Dict[str, Any] = {'suite': f'stage1_controlled_split_v183_{name}', 'config': vars(args), 'intervention': {'name': name, **spec}, 'case_order': list(RUN_CASES), 'cases': {}}
    for case_name in RUN_CASES:
        cfg = case_configs[case_name]
        cfg2 = replace(
            cfg,
            floating_support_center_k=cfg.floating_support_center_k * spec['floating_support_center_k_multiplier'],
            floating_support_radial_k=cfg.floating_support_radial_k * spec['floating_support_radial_k_multiplier'],
            vestibular_rotation_tangential_gain=cfg.vestibular_rotation_tangential_gain * spec['vestibular_rotation_tangential_gain_multiplier'],
        )
        report['cases'][case_name] = _run_case(idir, case_name, cfg2, window_size=args.window_size, stride=args.stride)
    (idir / 'process_calculator_protocol_report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    return idir


def _summarize_intervention(name: str, idir: Path) -> Dict[str, Any]:
    tangential_reductions = []
    mode_deltas = []
    shell_deltas = []
    proto_deltas = []
    cases = []
    readout_nonrotation_cases = 0
    interface_nonrotation_cases = 0
    for case_name in RUN_CASES:
        base = _case_vectors(BASELINE_DIR / case_name)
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
    return {'intervention': name, 'average_dynamic_delta': _round_nested(avg), 'cases': cases}


def main() -> None:
    _ensure_baseline()
    rows = []
    for name, spec in INTERVENTIONS.items():
        idir = _run_intervention(name, spec)
        rows.append(_summarize_intervention(name, idir))
    ranked = sorted(rows, key=lambda x: (x['average_dynamic_delta']['readout_shell_virtualization_drop'], x['average_dynamic_delta']['interface_protocol_transport_drop']), reverse=True)
    summary = {
        'cases_total': len(RUN_CASES),
        'seed': 7,
        'interventions': [{
            'intervention': row['intervention'],
            **row['average_dynamic_delta'],
        } for row in ranked],
        'best_direct_downstream_split': ranked[0]['intervention'],
        'statement': 'v183 performs a current floating-regime controlled split between preload-like background support and vestibular rotation tangential gain direct feed on the rotation panel.',
    }
    report = {
        'suite': 'stage1_controlled_split_v183',
        'baseline_protocol': str((BASELINE_DIR / 'process_calculator_protocol_report.json').relative_to(ROOT)),
        'summary': summary,
        'interventions': rows,
    }
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / 'stage1_controlled_split_report_v183.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    (OUTDIR / 'stage1_controlled_split_summary_v183.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2))
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
