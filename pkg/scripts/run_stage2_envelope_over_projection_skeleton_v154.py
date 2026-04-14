from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from cell_sphere_core.engine.main_loop import GravityConfig, run_gravity
from cell_sphere_core.stage2.envelope import build_projection_envelope_trace, summarize_projection_envelope_trace

CASES = ('translation_x_pos', 'translation_x_neg')


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description='Run the stage2 continuous envelope prototype over the stage1 projection skeleton.')
    p.add_argument('--scales', type=str, default='55,384')
    p.add_argument('--t-end', type=float, default=0.09)
    p.add_argument('--dt', type=float, default=0.0011)
    p.add_argument('--translation-accel', type=float, default=85.0)
    p.add_argument('--onset-fraction', type=float, default=0.24)
    p.add_argument('--duration-fraction', type=float, default=0.42)
    p.add_argument('--sigma', type=float, default=0.85)
    p.add_argument('--outdir', type=str, default='outputs/stage2_envelope_over_projection_skeleton_v154')
    p.add_argument('--rng-seed', type=int, default=7)
    return p.parse_args()


def _base_config(args: argparse.Namespace, num_cells: int, *, sign: float) -> GravityConfig:
    return GravityConfig(
        num_cells=num_cells,
        t_end=args.t_end,
        dt=args.dt,
        disable_gravity=True,
        sensor_record_every=max(1, int((args.t_end / args.dt) / 12)),
        record_every=max(1, int((args.t_end / args.dt) / 12)),
        vestibular_onset_fraction=args.onset_fraction,
        vestibular_duration_fraction=args.duration_fraction,
        vestibular_motion='translation',
        vestibular_linear_accel=args.translation_accel,
        vestibular_linear_axis='x',
        vestibular_linear_sign=sign,
        floating_support_center_k=22.0,
        floating_support_com_damping_c=9.9,
        floating_support_radial_k=34.0,
        floating_support_radial_shell_bias=0.70,
        floating_support_internal_drag_c=8.7,
        floating_support_center_scale_active=0.12,
        floating_support_radial_scale_active=0.88,
        tissue_inner_damping_scale=1.75,
        tissue_outer_damping_scale=0.82,
        tissue_outer_shear_scale=1.60,
        tissue_band_radial_damping_c=7.35,
        tissue_band_tangential_damping_c=2.0,
        tissue_radial_rate_damping_c=3.6,
        tissue_shell_tangential_damping_c=1.6,
        tissue_shell_neighbor_support_k=12.0,
        rng_seed=int(args.rng_seed),
    )


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding='utf-8'))


def _run_case(scale_dir: Path, case_name: str, cfg: GravityConfig, sigma: float) -> dict[str, Any]:
    outdir = scale_dir / case_name
    result = run_gravity(cfg, outdir=outdir, save_outputs=True)
    process_trace = _load_json(outdir / 'motion_state_trace.json')
    readout_trace = _load_json(outdir / 'readout_trace.json')
    interface_trace = _load_json(outdir / 'interface_trace.json')
    envelope_trace = build_projection_envelope_trace(process_trace, readout_trace, interface_trace, sigma=sigma)
    envelope_summary = summarize_projection_envelope_trace(envelope_trace)
    (outdir / 'stage2_envelope_trace_v154.json').write_text(json.dumps(envelope_trace, ensure_ascii=False, indent=2), encoding='utf-8')
    (outdir / 'stage2_envelope_summary_v154.json').write_text(json.dumps(envelope_summary, ensure_ascii=False, indent=2), encoding='utf-8')
    process_diag = result.summary.get('process_state_diagnostics', {})
    readout_diag = result.summary.get('external_readout_diagnostics', {})
    interface_diag = result.summary.get('mirror_interface_diagnostics', {})
    return {
        'near_sphere_score': float(result.summary.get('near_sphere_score', 0.0)),
        'process_motion_class': str(process_diag.get('active_summary', {}).get('dominant_motion_class') or process_diag.get('dominant_motion_class', 'unknown')),
        'readout_class': str(readout_diag.get('active_summary', {}).get('dominant_readout_class') or readout_diag.get('dominant_readout_class', 'unknown')),
        'interface_class': str(interface_diag.get('active_summary', {}).get('dominant_interface_class') or interface_diag.get('dominant_interface_class', 'unknown')),
        'envelope_summary': envelope_summary,
    }


def run_suite(args: argparse.Namespace) -> dict[str, Any]:
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    scales = [int(part.strip()) for part in args.scales.split(',') if part.strip()]
    report: dict[str, Any] = {
        'suite': 'stage2_envelope_over_projection_skeleton_v154',
        'config': vars(args),
        'scales': {},
    }
    for num_cells in scales:
        scale_dir = outdir / f'n{num_cells}'
        scale_dir.mkdir(parents=True, exist_ok=True)
        report['scales'][str(num_cells)] = {}
        report['scales'][str(num_cells)]['translation_x_pos'] = _run_case(scale_dir, 'translation_x_pos', _base_config(args, num_cells, sign=1.0), args.sigma)
        report['scales'][str(num_cells)]['translation_x_neg'] = _run_case(scale_dir, 'translation_x_neg', _base_config(args, num_cells, sign=-1.0), args.sigma)
    report_path = outdir / 'stage2_envelope_over_projection_skeleton_report_v154.json'
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    report['report_path'] = str(report_path)
    return report


def main() -> None:
    args = parse_args()
    report = run_suite(args)
    print(f'输出目录: {args.outdir}')
    print(f'协议报告: {report["report_path"]}')


if __name__ == '__main__':
    main()
