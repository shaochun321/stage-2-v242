from __future__ import annotations

import json, subprocess, sys
from pathlib import Path
from cell_sphere_core.engine.main_loop import GravityConfig, run_gravity
from cell_sphere_core.stage2.envelope import build_projection_envelope_trace
from cell_sphere_core.stage2.origin_compare import summarize_origin_mode_run, compare_origin_mode_snapshots

def _common(sign:float, seed:int):
    return dict(num_cells=24,t_end=0.04,dt=0.0015,disable_gravity=True,record_every=4,sensor_record_every=4,vestibular_motion='translation',vestibular_linear_axis='x',vestibular_linear_accel=60.0,vestibular_linear_sign=sign,tissue_band_radial_damping_c=7.35,tissue_radial_rate_damping_c=3.6,tissue_shell_neighbor_support_k=12.0,floating_support_center_k=22.0,floating_support_radial_k=34.0,rng_seed=seed)

def test_origin_modes_change_reference_frame(tmp_path: Path):
    run_gravity(GravityConfig(**_common(1.0,7), sensor_origin_mode='inner_anchor_center'), outdir=tmp_path/'inner', save_outputs=True)
    run_gravity(GravityConfig(**_common(1.0,7), sensor_origin_mode='global_centroid'), outdir=tmp_path/'global', save_outputs=True)
    inner=json.loads((tmp_path/'inner'/'sensor_trace.json').read_text())
    glob=json.loads((tmp_path/'global'/'sensor_trace.json').read_text())
    assert inner[0]['reference_frame']['origin_type']=='inner_anchor_center'
    assert glob[0]['reference_frame']['origin_type']=='global_centroid'

def test_origin_mode_snapshot_and_compare(tmp_path: Path):
    snaps={}
    for mode in ('inner_anchor_center','global_centroid'):
        outdir=tmp_path/mode
        run_gravity(GravityConfig(**_common(-1.0,8), sensor_origin_mode=mode), outdir=outdir, save_outputs=True)
        sensor=json.loads((outdir/'sensor_trace.json').read_text())
        process=json.loads((outdir/'motion_state_trace.json').read_text())
        readout=json.loads((outdir/'readout_trace.json').read_text())
        interface=json.loads((outdir/'interface_trace.json').read_text())
        env=build_projection_envelope_trace(process, readout, interface)
        snaps[mode]=summarize_origin_mode_run(sensor, process, readout, interface, env, origin_mode=mode)
    diff=compare_origin_mode_snapshots(snaps['inner_anchor_center'], snaps['global_centroid'])
    assert diff['origin_shift_norm'] >= 0.0 and 'alignment_gap_delta' in diff

def test_protocol_script_runs(tmp_path: Path):
    outdir=tmp_path/'out'; repo=Path(__file__).resolve().parents[1]; env=dict(PYTHONPATH=str(repo/'src'))
    cmd=[sys.executable, str(repo/'scripts'/'run_origin_dual_mode_comparison_v155.py'),'--scales','24','--seeds','7','--t-end','0.04','--dt','0.0015','--outdir',str(outdir)]
    completed=subprocess.run(cmd, check=True, capture_output=True, text=True, env=env)
    assert '协议报告' in completed.stdout
    report=json.loads((outdir/'origin_dual_mode_comparison_report_v155.json').read_text())
    case=report['scales']['24']['seed_7']['translation_x_pos']
    assert 'comparison' in case and set(case['origin_modes'].keys())=={'inner_anchor_center','global_centroid'}
