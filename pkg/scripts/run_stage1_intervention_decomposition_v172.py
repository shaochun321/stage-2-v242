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
from scripts.run_process_calculator_protocol import (
    CASE_ORDER,
    _run_case,
    build_case_configs,
    parse_args,
    run_protocol_suite,
)

BASELINE_DIR = ROOT / 'outputs' / 'stage1_activation_protocol_v171_baseline'
OUTDIR = ROOT / 'outputs' / 'stage1_intervention_decomposition_v172'
DYNAMIC_CASES = tuple(c for c in CASE_ORDER if c != 'floating_static')

INTERVENTIONS: Dict[str, Dict[str, float]] = {
    'pure_tangential_damping_cut': {
        'band_tangential_multiplier': 1.12,
        'shell_tangential_multiplier': 1.12,
        'floor_tangential_multiplier': 1.06,
        'surface_tangential_gain_multiplier': 1.0,
        'vestibular_rotation_tangential_gain_multiplier': 1.0,
        'outer_shear_multiplier': 1.0,
    },
    'pure_tangential_support_cut': {
        'band_tangential_multiplier': 1.0,
        'shell_tangential_multiplier': 1.0,
        'floor_tangential_multiplier': 1.0,
        'surface_tangential_gain_multiplier': 0.85,
        'vestibular_rotation_tangential_gain_multiplier': 0.85,
        'outer_shear_multiplier': 1.0,
    },
    'pure_outer_shear_cut': {
        'band_tangential_multiplier': 1.0,
        'shell_tangential_multiplier': 1.0,
        'floor_tangential_multiplier': 1.0,
        'surface_tangential_gain_multiplier': 1.0,
        'vestibular_rotation_tangential_gain_multiplier': 1.0,
        'outer_shear_multiplier': 0.85,
    },
}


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


def _run_intervention(name: str, spec: Dict[str, float]) -> Path:
    intervention_dir = ROOT / 'outputs' / f'stage1_activation_protocol_v172_{name}'
    if (intervention_dir / 'process_calculator_protocol_report.json').exists():
        return intervention_dir
    args = parse_args()
    args.outdir = str(intervention_dir)
    intervention_dir.mkdir(parents=True, exist_ok=True)
    case_configs = build_case_configs(args)
    report: Dict[str, Any] = {
        'suite': f'process_calculator_protocol_v172_{name}',
        'config': vars(args),
        'intervention': {'name': name, **spec},
        'case_order': list(CASE_ORDER),
        'cases': {},
    }
    for case_name in CASE_ORDER:
        cfg = case_configs[case_name]
        cfg2 = replace(
            cfg,
            tissue_band_tangential_damping_c=cfg.tissue_band_tangential_damping_c * spec['band_tangential_multiplier'],
            tissue_shell_tangential_damping_c=cfg.tissue_shell_tangential_damping_c * spec['shell_tangential_multiplier'],
            floor_tangential_c=cfg.floor_tangential_c * spec['floor_tangential_multiplier'],
            surface_tangential_gain=cfg.surface_tangential_gain * spec['surface_tangential_gain_multiplier'],
            vestibular_rotation_tangential_gain=cfg.vestibular_rotation_tangential_gain * spec['vestibular_rotation_tangential_gain_multiplier'],
            tissue_outer_shear_scale=cfg.tissue_outer_shear_scale * spec['outer_shear_multiplier'],
        )
        report['cases'][case_name] = _run_case(intervention_dir, case_name, cfg2, window_size=args.window_size, stride=args.stride)
    path = intervention_dir / 'process_calculator_protocol_report.json'
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2))
    return intervention_dir


def _summarize_intervention(name: str, intervention_dir: Path) -> Dict[str, Any]:
    tangential_reductions = []
    mode_deltas = []
    shell_deltas = []
    proto_deltas = []
    cases = []
    for case_name in CASE_ORDER:
        base = _case_vectors(BASELINE_DIR / case_name)
        inter = _case_vectors(intervention_dir / case_name)
        delta = {
            'sensor': {k: base['sensor'][k] - inter['sensor'][k] for k in base['sensor']},
            'process': {k: base['process'][k] - inter['process'][k] for k in base['process']},
            'readout': {k: base['readout'][k] - inter['readout'][k] for k in base['readout']},
            'interface': {k: base['interface'][k] - inter['interface'][k] for k in base['interface']},
        }
        cases.append({'case': case_name, 'delta': _round_nested(delta)})
        if case_name in DYNAMIC_CASES:
            tangential_reductions.append(delta['sensor']['tangential_motion'])
            mode_deltas.append(delta['process']['mode_contrast'])
            shell_deltas.append(delta['readout']['shell_virtualization'])
            proto_deltas.append(delta['interface']['protocol_transport'])
    avg = {
        'sensor_tangential_motion_reduction': sum(tangential_reductions) / max(len(tangential_reductions), 1),
        'process_mode_contrast_drop': sum(mode_deltas) / max(len(mode_deltas), 1),
        'readout_shell_virtualization_drop': sum(shell_deltas) / max(len(shell_deltas), 1),
        'interface_protocol_transport_drop': sum(proto_deltas) / max(len(proto_deltas), 1),
    }
    return {
        'intervention': name,
        'average_dynamic_delta': _round_nested(avg),
        'cases': cases,
    }


def main() -> None:
    _ensure_baseline()
    interventions = []
    for name, spec in INTERVENTIONS.items():
        idir = _run_intervention(name, spec)
        interventions.append(_summarize_intervention(name, idir))

    ranked = sorted(
        interventions,
        key=lambda x: (
            x['average_dynamic_delta']['readout_shell_virtualization_drop'],
            x['average_dynamic_delta']['interface_protocol_transport_drop'],
        ),
        reverse=True,
    )
    summary = {
        'cases_total': len(CASE_ORDER),
        'dynamic_cases': len(DYNAMIC_CASES),
        'interventions': [{
            'intervention': row['intervention'],
            **row['average_dynamic_delta'],
        } for row in ranked],
        'best_shell_reader_cut': ranked[0]['intervention'],
        'statement': 'v172 decomposes the mixed v171 cut into cleaner single-parameter style intervention groups and compares how each affects tangential motion, mode_contrast, shell_virtualization, and protocol_transport.',
    }
    report = {
        'suite': 'stage1_intervention_decomposition_v172',
        'baseline_protocol': str((BASELINE_DIR / 'process_calculator_protocol_report.json').relative_to(ROOT)),
        'summary': summary,
        'interventions': interventions,
    }
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / 'stage1_intervention_decomposition_report_v172.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    (OUTDIR / 'stage1_intervention_decomposition_summary_v172.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2))
    (ROOT / 'STAGE1_INTERVENTION_DECOMPOSITION_v172.md').write_text(
        '# Stage-1 Intervention Decomposition v172\n\n'
        'This step splits the mixed v171 tangential cut into cleaner intervention groups.\n\n'
        '## Ranked interventions by reader/interface suppression\n' + '\n'.join(
            f"- {row['intervention']}: tangential_motion Δ={row['sensor_tangential_motion_reduction']}, mode_contrast Δ={row['process_mode_contrast_drop']}, shell_virtualization Δ={row['readout_shell_virtualization_drop']}, protocol_transport Δ={row['interface_protocol_transport_drop']}"
            for row in summary['interventions']
        ) + '\n\n'
        f"- best current shell/interface suppression: {summary['best_shell_reader_cut']}\n\n"
        'Interpretation: this is still simulator-level small intervention tracing, but now with cleaner factor separation than v171.\n'
    )
    (ROOT / 'OPERATION_GUIDE_v172.md').write_text(
        '# Operation Guide v172\n\n'
        '## What v172 is\n'
        '- A Stage-1 simulator-level intervention decomposition profile\n'
        '- Continues the mainline implementation profile path\n'
        '- Splits the mixed tangential cut into cleaner intervention groups\n\n'
        '## Run\n'
        '```bash\n'
        'PYTHONPATH=src python scripts/run_stage1_intervention_decomposition_v172.py\n'
        '```\n\n'
        '## Read first\n'
        '- STAGE1_INTERVENTION_DECOMPOSITION_v172.md\n'
        '- outputs/stage1_intervention_decomposition_v172/stage1_intervention_decomposition_summary_v172.json\n'
    )
    (ROOT / 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v172.md').write_text(
        '# Decision Log and Route Changes Stage1 v172\n\n'
        '- Continue on the Stage-1 mainline implementation profile path.\n'
        '- Split the mixed v171 tangential intervention into cleaner groups: pure tangential damping, pure tangential support, pure outer shear.\n'
        '- Compare which factor most directly reduces shell_virtualization and protocol_transport.\n'
        '- Keep the scope at simulator-level small intervention, not high-level audit expansion.\n'
    )
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
