from __future__ import annotations

import json
from pathlib import Path
import sys
from typing import Dict, List

import numpy as np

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
from scripts.run_process_calculator_protocol import parse_args as parse_protocol_args, run_protocol_suite

SOURCE = ROOT / 'outputs' / 'stage1_activation_protocol_v170'
OUTDIR = ROOT / 'outputs' / 'stage1_semi_intervention_tracing_v170'
CASE_ORDER = (
    'floating_static',
    'translation_x_pos',
    'translation_x_neg',
    'rotation_z_pos',
    'rotation_z_neg',
)
DYNAMIC_CASES = tuple(c for c in CASE_ORDER if c != 'floating_static')
INTERVENTION_TARGETS = ('tangential_motion', 'accel_norm', 'compression', 'sag')
INTERVENTION_FRACTION = 0.10
RIDGE_LAMBDA = 0.10


def _load(path: Path):
    return json.loads(path.read_text())


def _vector(rows, active_idx, inactive_idx, fns) -> Dict[str, float]:
    return {name: _component_delta(rows, active_idx, inactive_idx, fn) for name, fn in fns.items()}


def _fit_nonnegative_ridge(X: np.ndarray, Y: np.ndarray, lam: float) -> np.ndarray:
    XtX_inv = np.linalg.inv(X.T @ X + lam * np.eye(X.shape[1]))
    cols = []
    for j in range(Y.shape[1]):
        beta = XtX_inv @ X.T @ Y[:, j]
        cols.append(np.clip(beta, 0.0, None))
    return np.stack(cols, axis=1)


def _round_nested(obj):
    if isinstance(obj, dict):
        return {k: _round_nested(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_round_nested(v) for v in obj]
    if isinstance(obj, (float, np.floating)):
        return round(float(obj), 6)
    return obj


def main() -> None:
    if not SOURCE.exists():
        protocol_args = parse_protocol_args()
        protocol_args.outdir = str(SOURCE)
        run_protocol_suite(protocol_args)

    sensor_names = list(_sensor_primitive_fns().keys())
    process_names = list(_process_primitive_fns().keys())
    readout_names = list(_readout_component_fns().keys())
    interface_names = list(_interface_component_fns().keys())

    case_vectors = []
    for case_name in CASE_ORDER:
        case_dir = SOURCE / case_name
        sensor_trace = _load(case_dir / 'sensor_trace.json')
        motion_trace = _load(case_dir / 'motion_state_trace.json')
        readout_trace = _load(case_dir / 'readout_trace.json')
        interface_trace = _load(case_dir / 'interface_network_trace.json')
        active_idx = [i for i, row in enumerate(motion_trace) if row.get('stimulus_active', False)]
        inactive_idx = [i for i in range(len(motion_trace)) if i not in active_idx]
        case_vectors.append({
            'case': case_name,
            'sensor': _vector(sensor_trace, active_idx, inactive_idx, _sensor_primitive_fns()),
            'process': _vector(motion_trace, active_idx, inactive_idx, _process_primitive_fns()),
            'readout': _vector(readout_trace, active_idx, inactive_idx, _readout_component_fns()),
            'interface': _vector(interface_trace, active_idx, inactive_idx, _interface_component_fns()),
        })

    X = np.array([[row['sensor'][n] for n in sensor_names] for row in case_vectors], dtype=float)
    Y = np.array([[row['process'][n] for n in process_names] for row in case_vectors], dtype=float)
    Z = np.array([[row['readout'][n] for n in readout_names] for row in case_vectors], dtype=float)
    Q = np.array([[row['interface'][n] for n in interface_names] for row in case_vectors], dtype=float)

    W_sp = _fit_nonnegative_ridge(X, Y, RIDGE_LAMBDA)
    W_pr = _fit_nonnegative_ridge(Y, Z, RIDGE_LAMBDA)
    W_ri = _fit_nonnegative_ridge(Z, Q, RIDGE_LAMBDA)

    mode_idx = process_names.index('mode_contrast')
    shell_idx = readout_names.index('shell_virtualization')
    proto_idx = interface_names.index('protocol_transport')

    interventions: List[Dict[str, object]] = []
    aggregate = {t: {'mode_contrast': [], 'shell_virtualization': [], 'protocol_transport': []} for t in INTERVENTION_TARGETS}
    for row in case_vectors:
        if row['case'] not in DYNAMIC_CASES:
            continue
        x = np.array([row['sensor'][n] for n in sensor_names], dtype=float)
        y = x @ W_sp
        z = y @ W_pr
        q = z @ W_ri
        case_result = {
            'case': row['case'],
            'base_sensor': _round_nested(dict(zip(sensor_names, x))),
            'predicted_process': _round_nested(dict(zip(process_names, y))),
            'predicted_readout': _round_nested(dict(zip(readout_names, z))),
            'predicted_interface': _round_nested(dict(zip(interface_names, q))),
            'interventions': [],
        }
        for target in INTERVENTION_TARGETS:
            idx = sensor_names.index(target)
            x_pert = x.copy()
            x_pert[idx] *= (1.0 - INTERVENTION_FRACTION)
            y_pert = x_pert @ W_sp
            z_pert = y_pert @ W_pr
            q_pert = z_pert @ W_ri
            delta_mode = float(y[mode_idx] - y_pert[mode_idx])
            delta_shell = float(z[shell_idx] - z_pert[shell_idx])
            delta_proto = float(q[proto_idx] - q_pert[proto_idx])
            aggregate[target]['mode_contrast'].append(delta_mode)
            aggregate[target]['shell_virtualization'].append(delta_shell)
            aggregate[target]['protocol_transport'].append(delta_proto)
            case_result['interventions'].append({
                'target_sensor_primitive': target,
                'fraction_reduction': INTERVENTION_FRACTION,
                'delta_process_mode_contrast': round(delta_mode, 6),
                'delta_readout_shell_virtualization': round(delta_shell, 6),
                'delta_interface_protocol_transport': round(delta_proto, 6),
            })
        interventions.append(case_result)

    strongest_to_mode = sorted(
        ({'sensor_primitive': s, 'weight': round(float(W_sp[i, mode_idx]), 6)} for i, s in enumerate(sensor_names)),
        key=lambda row: (-row['weight'], row['sensor_primitive'])
    )
    average_intervention_effects = []
    for target, vals in aggregate.items():
        average_intervention_effects.append({
            'target_sensor_primitive': target,
            'avg_delta_process_mode_contrast': round(float(np.mean(vals['mode_contrast'])), 6),
            'avg_delta_readout_shell_virtualization': round(float(np.mean(vals['shell_virtualization'])), 6),
            'avg_delta_interface_protocol_transport': round(float(np.mean(vals['protocol_transport'])), 6),
        })
    average_intervention_effects.sort(key=lambda row: (-row['avg_delta_process_mode_contrast'], row['target_sensor_primitive']))

    summary = {
        'cases_total': len(CASE_ORDER),
        'dynamic_cases_intervened': len(DYNAMIC_CASES),
        'intervention_fraction': INTERVENTION_FRACTION,
        'ridge_lambda': RIDGE_LAMBDA,
        'strongest_sensor_to_mode_contrast_links': strongest_to_mode,
        'average_intervention_effects': average_intervention_effects,
        'statement': 'v170 performs semi-intervention tracing on a positive ridge surrogate: reduce one sensor primitive by 10% and predict the downstream drop in mode_contrast, shell_virtualization, and protocol_transport.',
        'caution': 'This is a surrogate semi-intervention over derived primitive vectors, not a full simulator-level causal ablation.',
    }
    report = {
        'suite': 'stage1_semi_intervention_tracing_v170',
        'source_protocol': str((SOURCE / 'process_calculator_protocol_report.json').relative_to(ROOT)),
        'case_order': list(CASE_ORDER),
        'sensor_primitives': sensor_names,
        'process_primitives': process_names,
        'readout_primitives': readout_names,
        'interface_primitives': interface_names,
        'weights': _round_nested({
            'sensor_to_process': {s: dict(zip(process_names, W_sp[i])) for i, s in enumerate(sensor_names)},
            'process_to_readout': {p: dict(zip(readout_names, W_pr[i])) for i, p in enumerate(process_names)},
            'readout_to_interface': {r: dict(zip(interface_names, W_ri[i])) for i, r in enumerate(readout_names)},
        }),
        'case_vectors': _round_nested(case_vectors),
        'interventions': interventions,
        'summary': summary,
    }

    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / 'stage1_semi_intervention_tracing_report_v170.json').write_text(json.dumps(report, indent=2, ensure_ascii=False))
    (OUTDIR / 'stage1_semi_intervention_tracing_summary_v170.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False))

    top_lines = '\n'.join(
        f"- {row['sensor_primitive']} -> mode_contrast (weight={row['weight']})" for row in strongest_to_mode[:6]
    )
    effect_lines = '\n'.join(
        f"- {row['target_sensor_primitive']}: Δmode_contrast={row['avg_delta_process_mode_contrast']}, Δshell_virtualization={row['avg_delta_readout_shell_virtualization']}, Δprotocol_transport={row['avg_delta_interface_protocol_transport']}" for row in average_intervention_effects
    )
    (ROOT / 'STAGE1_SEMI_INTERVENTION_TRACING_v170.md').write_text(
        '# Stage-1 Semi-Intervention Tracing v170\n\n'
        'This step moves from primitive attribution toward a surrogate semi-intervention. It reduces one sensor primitive by 10% and predicts the downstream change in process/readout/interface primitives.\n\n'
        '## What v170 is\n'
        '- still mainline-side, not an audit extension\n'
        '- a semi-intervention over primitive vectors\n'
        '- more causal than naming, but not yet full simulator-level ablation\n\n'
        '## Strongest sensor -> mode_contrast links\n'
        f'{top_lines}\n\n'
        '## Average intervention effects across dynamic cases\n'
        f'{effect_lines}\n\n'
        f"- caution: {summary['caution']}\n"
    )
    (ROOT / 'OPERATION_GUIDE_v170.md').write_text(
        '# Operation Guide v170\n\n'
        '## What v170 is\n'
        '- A Stage-1 semi-intervention tracing profile\n'
        '- Still mainline-side, not an audit extension\n'
        '- Uses a positive ridge surrogate over primitive vectors\n\n'
        '## Run\n'
        '```bash\n'
        'PYTHONPATH=src python scripts/run_stage1_semi_intervention_tracing_v170.py\n'
        '```\n\n'
        '## Read first\n'
        '- STAGE1_SEMI_INTERVENTION_TRACING_v170.md\n'
        '- outputs/stage1_semi_intervention_tracing_v170/stage1_semi_intervention_tracing_summary_v170.json\n'
    )
    (ROOT / 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v170.md').write_text(
        '# Decision Log and Route Changes Stage1 v170\n\n'
        '- Continue on the Stage-1 mainline implementation profile path.\n'
        '- Move from primitive mapping toward semi-intervention tracing.\n'
        '- Reduce one sensor primitive by 10 percent and predict downstream change in mode_contrast, shell_virtualization, and protocol_transport.\n'
        '- Keep an explicit caution that this is still a surrogate causal step, not full simulator-level ablation.\n'
    )
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
