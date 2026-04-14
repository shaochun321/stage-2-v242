from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path
import sys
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
from scripts.run_process_calculator_protocol import (
    CASE_ORDER,
    _run_case,
    build_case_configs,
    parse_args,
    run_protocol_suite,
)

BASELINE_DIR = ROOT / 'outputs' / 'stage1_activation_protocol_v171_baseline'
INTERVENTION_DIR = ROOT / 'outputs' / 'stage1_activation_protocol_v171_tangential_cut'
OUTDIR = ROOT / 'outputs' / 'stage1_simulator_intervention_tracing_v171'
DYNAMIC_CASES = tuple(c for c in CASE_ORDER if c != 'floating_static')

INTERVENTION_NAME = 'tangential_support_cut_with_light_damping'
BAND_TANGENTIAL_MULT = 1.10
SHELL_TANGENTIAL_MULT = 1.10
FLOOR_TANGENTIAL_MULT = 1.05


def _load(path: Path):
    return json.loads(path.read_text())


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


def _round_nested(obj):
    if isinstance(obj, dict):
        return {k: _round_nested(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_round_nested(v) for v in obj]
    if isinstance(obj, float):
        return round(obj, 6)
    return obj


def _ensure_baseline() -> None:
    if (BASELINE_DIR / 'process_calculator_protocol_report.json').exists():
        return
    args = parse_args()
    args.outdir = str(BASELINE_DIR)
    run_protocol_suite(args)


def _run_intervention() -> None:
    if (INTERVENTION_DIR / 'process_calculator_protocol_report.json').exists():
        return
    args = parse_args()
    args.outdir = str(INTERVENTION_DIR)
    INTERVENTION_DIR.mkdir(parents=True, exist_ok=True)
    case_configs = build_case_configs(args)
    report: Dict[str, Any] = {
        'suite': 'process_calculator_protocol_v171_tangential_cut',
        'config': vars(args),
        'intervention': {
            'name': INTERVENTION_NAME,
            'band_tangential_multiplier': BAND_TANGENTIAL_MULT,
            'shell_tangential_multiplier': SHELL_TANGENTIAL_MULT,
            'floor_tangential_multiplier': FLOOR_TANGENTIAL_MULT,
        },
        'case_order': list(CASE_ORDER),
        'cases': {},
    }
    for case_name in CASE_ORDER:
        cfg = case_configs[case_name]
        cfg2 = replace(
            cfg,
            tissue_band_tangential_damping_c=cfg.tissue_band_tangential_damping_c * BAND_TANGENTIAL_MULT,
            tissue_shell_tangential_damping_c=cfg.tissue_shell_tangential_damping_c * SHELL_TANGENTIAL_MULT,
            floor_tangential_c=cfg.floor_tangential_c * FLOOR_TANGENTIAL_MULT,
            surface_tangential_gain=cfg.surface_tangential_gain * 0.85,
            tissue_outer_shear_scale=cfg.tissue_outer_shear_scale * 0.85,
            vestibular_rotation_tangential_gain=cfg.vestibular_rotation_tangential_gain * 0.85,
        )
        report['cases'][case_name] = _run_case(INTERVENTION_DIR, case_name, cfg2, window_size=args.window_size, stride=args.stride)
    path = INTERVENTION_DIR / 'process_calculator_protocol_report.json'
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2))


def main() -> None:
    _ensure_baseline()
    _run_intervention()

    cases = []
    tangential_reductions = []
    mode_deltas = []
    shell_deltas = []
    proto_deltas = []
    for case_name in CASE_ORDER:
        base = _case_vectors(BASELINE_DIR / case_name)
        inter = _case_vectors(INTERVENTION_DIR / case_name)
        row = {
            'case': case_name,
            'baseline': _round_nested(base),
            'intervention': _round_nested(inter),
            'delta': _round_nested({
                'sensor': {k: base['sensor'][k] - inter['sensor'][k] for k in base['sensor']},
                'process': {k: base['process'][k] - inter['process'][k] for k in base['process']},
                'readout': {k: base['readout'][k] - inter['readout'][k] for k in base['readout']},
                'interface': {k: base['interface'][k] - inter['interface'][k] for k in base['interface']},
            }),
        }
        cases.append(row)
        if case_name in DYNAMIC_CASES:
            tangential_reductions.append(base['sensor']['tangential_motion'] - inter['sensor']['tangential_motion'])
            mode_deltas.append(base['process']['mode_contrast'] - inter['process']['mode_contrast'])
            shell_deltas.append(base['readout']['shell_virtualization'] - inter['readout']['shell_virtualization'])
            proto_deltas.append(base['interface']['protocol_transport'] - inter['interface']['protocol_transport'])

    summary = {
        'cases_total': len(CASE_ORDER),
        'dynamic_cases': len(DYNAMIC_CASES),
        'intervention_name': INTERVENTION_NAME,
        'average_dynamic_delta': _round_nested({
            'sensor_tangential_motion_reduction': sum(tangential_reductions) / max(len(tangential_reductions), 1),
            'process_mode_contrast_drop': sum(mode_deltas) / max(len(mode_deltas), 1),
            'readout_shell_virtualization_drop': sum(shell_deltas) / max(len(shell_deltas), 1),
            'interface_protocol_transport_drop': sum(proto_deltas) / max(len(proto_deltas), 1),
        }),
        'statement': 'v171 performs a simulator-level small intervention by cutting tangential support and rerunning the protocol to compare baseline vs intervention outputs.',
        'caution': 'This is closer to causal tracing than v170 because it reruns the simulator, but it is still a small parameter intervention rather than an isolated primitive generator knockout. In the current baseline it reduces tangential motion and downstream reader transport while process mode_contrast partially rebounds, suggesting compensation at the process layer.',
    }
    report = {
        'suite': 'stage1_simulator_intervention_tracing_v171',
        'baseline_protocol': str((BASELINE_DIR / 'process_calculator_protocol_report.json').relative_to(ROOT)),
        'intervention_protocol': str((INTERVENTION_DIR / 'process_calculator_protocol_report.json').relative_to(ROOT)),
        'summary': summary,
        'cases': cases,
    }

    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / 'stage1_simulator_intervention_tracing_report_v171.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    (OUTDIR / 'stage1_simulator_intervention_tracing_summary_v171.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2))

    avg = summary['average_dynamic_delta']
    (ROOT / 'STAGE1_SIMULATOR_INTERVENTION_TRACING_v171.md').write_text(
        '# Stage-1 Simulator Intervention Tracing v171\n\n'
        'This step moves from surrogate semi-intervention to a small simulator-level intervention. It reruns the process protocol after increasing tangential damping terms and compares baseline vs intervention outputs.\n\n'
        '## Intervention\n'
        f'- name: {INTERVENTION_NAME}\n'
        f'- band tangential damping x {BAND_TANGENTIAL_MULT}\n'
        f'- shell tangential damping x {SHELL_TANGENTIAL_MULT}\n'
        f'- floor tangential damping x {FLOOR_TANGENTIAL_MULT}\n\n'
        '## Average dynamic effect\n'
        f"- tangential_motion reduction: {avg['sensor_tangential_motion_reduction']}\n"
        f"- mode_contrast signed delta (baseline - intervention): {avg['process_mode_contrast_drop']}\n"
        f"- shell_virtualization drop: {avg['readout_shell_virtualization_drop']}\n"
        f"- protocol_transport drop: {avg['interface_protocol_transport_drop']}\n\n"
        f"- caution: {summary['caution']}\n"
    )
    (ROOT / 'OPERATION_GUIDE_v171.md').write_text(
        '# Operation Guide v171\n\n'
        '## What v171 is\n'
        '- A Stage-1 simulator-level small intervention tracing profile\n'
        '- Still mainline-side, not an audit extension\n'
        '- Reruns the protocol after increasing tangential damping\n\n'
        '## Run\n'
        '```bash\n'
        'PYTHONPATH=src python scripts/run_stage1_simulator_intervention_tracing_v171.py\n'
        '```\n\n'
        '## Read first\n'
        '- STAGE1_SIMULATOR_INTERVENTION_TRACING_v171.md\n'
        '- outputs/stage1_simulator_intervention_tracing_v171/stage1_simulator_intervention_tracing_summary_v171.json\n'
    )
    (ROOT / 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v171.md').write_text(
        '# Decision Log and Route Changes Stage1 v171\n\n'
        '- Continue on the Stage-1 mainline implementation profile path.\n'
        '- Move from surrogate semi-intervention toward simulator-level small intervention.\n'
        '- Use increased tangential damping as a physically interpretable small cut.\n'
        '- Compare baseline vs rerun protocol on sensor tangential motion, process mode_contrast, readout shell_virtualization, and interface protocol_transport.\n'
    )

    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
