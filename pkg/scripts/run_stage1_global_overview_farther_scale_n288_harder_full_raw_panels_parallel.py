from __future__ import annotations

import argparse
import os
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

THIS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = THIS_DIR.parent
os.environ.setdefault('MPLCONFIGDIR', str(PROJECT_ROOT / '.mplconfig'))
SRC_DIR = PROJECT_ROOT / 'src'
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from cell_sphere_core.engine.main_loop import GravityConfig, run_gravity

REQUIRED = ['summary.json', 'interface_trace.json', 'interface_network_trace.json', 'interface_temporal_trace.json']


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description='Parallel raw-panel generator for N288 harder overview-first panels.')
    p.add_argument('--outdir', type=str, required=True)
    p.add_argument('--num-cells', type=int, nargs='+', required=True)
    p.add_argument('--seeds', type=int, nargs='+', required=True)
    p.add_argument('--workers', type=int, default=min(8, (os.cpu_count() or 4)))
    p.add_argument('--t-end', type=float, default=0.12)
    p.add_argument('--dt', type=float, default=0.001)
    p.add_argument('--record-every', type=int, default=10)
    p.add_argument('--sensor-record-every', type=int, default=10)
    p.add_argument('--force', action='store_true')
    return p.parse_args()


def build_cases() -> dict[str, dict[str, Any]]:
    return {
        'baseline': {'disable_gravity': True},
        'translation_x_pos_early_soft': {
            'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': 1.0,
            'vestibular_linear_accel': 240.0, 'vestibular_onset_fraction': 0.25, 'vestibular_duration_fraction': 0.50,
        },
        'translation_x_pos_mid_sharp': {
            'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': 1.0,
            'vestibular_linear_accel': 360.0, 'vestibular_onset_fraction': 0.44, 'vestibular_duration_fraction': 0.32,
        },
        'translation_x_pos_late_balanced': {
            'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': 1.0,
            'vestibular_linear_accel': 300.0, 'vestibular_onset_fraction': 0.58, 'vestibular_duration_fraction': 0.46,
        },
        'translation_x_neg_early_soft': {
            'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': -1.0,
            'vestibular_linear_accel': 240.0, 'vestibular_onset_fraction': 0.25, 'vestibular_duration_fraction': 0.50,
        },
        'translation_x_neg_mid_sharp': {
            'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': -1.0,
            'vestibular_linear_accel': 360.0, 'vestibular_onset_fraction': 0.44, 'vestibular_duration_fraction': 0.32,
        },
        'translation_x_neg_late_balanced': {
            'disable_gravity': True, 'vestibular_motion': 'translation', 'vestibular_linear_axis': 'x', 'vestibular_linear_sign': -1.0,
            'vestibular_linear_accel': 300.0, 'vestibular_onset_fraction': 0.58, 'vestibular_duration_fraction': 0.46,
        },
        'rotation_z_pos_early_soft': {
            'disable_gravity': True, 'vestibular_motion': 'rotation', 'vestibular_rotation_axis': 'z', 'vestibular_rotation_sign': 1.0,
            'vestibular_angular_accel': 2400.0, 'vestibular_onset_fraction': 0.25, 'vestibular_duration_fraction': 0.50,
        },
        'rotation_z_pos_mid_sharp': {
            'disable_gravity': True, 'vestibular_motion': 'rotation', 'vestibular_rotation_axis': 'z', 'vestibular_rotation_sign': 1.0,
            'vestibular_angular_accel': 3600.0, 'vestibular_onset_fraction': 0.44, 'vestibular_duration_fraction': 0.32,
        },
        'rotation_z_pos_late_balanced': {
            'disable_gravity': True, 'vestibular_motion': 'rotation', 'vestibular_rotation_axis': 'z', 'vestibular_rotation_sign': 1.0,
            'vestibular_angular_accel': 3000.0, 'vestibular_onset_fraction': 0.58, 'vestibular_duration_fraction': 0.46,
        },
    }


def run_one(task: tuple[int, int, str, dict[str, Any], str, float, float, int, int, bool]) -> tuple[int, int, str, str]:
    n, seed, case_name, params, outdir_str, t_end, dt, record_every, sensor_record_every, force = task
    case_dir = Path(outdir_str) / f'N{n}' / f'seed_{seed}' / case_name
    case_dir.mkdir(parents=True, exist_ok=True)
    if (not force) and all((case_dir / r).exists() for r in REQUIRED):
        return n, seed, case_name, 'cached'
    cfg = GravityConfig(
        num_cells=n,
        rng_seed=seed,
        t_end=t_end,
        dt=dt,
        record_every=record_every,
        sensor_record_every=sensor_record_every,
        **params,
    )
    run_gravity(cfg, outdir=case_dir, save_outputs=True)
    return n, seed, case_name, 'built'


def main() -> None:
    args = parse_args()
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    cases = build_cases()
    tasks = [
        (n, seed, case_name, params, str(outdir), args.t_end, args.dt, args.record_every, args.sensor_record_every, args.force)
        for n in args.num_cells for seed in args.seeds for case_name, params in cases.items()
    ]
    built = 0
    cached = 0
    total = len(tasks)
    print(f'[start] outdir={outdir} tasks={total} workers={args.workers}', flush=True)
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        futures = [ex.submit(run_one, task) for task in tasks]
        done = 0
        for fut in as_completed(futures):
            n, seed, case_name, status = fut.result()
            done += 1
            if status == 'built':
                built += 1
            else:
                cached += 1
            print(f'[{done}/{total}] {status} N{n} seed {seed} {case_name}', flush=True)
    print(f'[done] built={built} cached={cached} total={total}', flush=True)


if __name__ == '__main__':
    main()
