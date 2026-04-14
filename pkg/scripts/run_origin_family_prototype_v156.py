from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from cell_sphere_core.engine.main_loop import GravityConfig, run_gravity
from cell_sphere_core.stage2.envelope import build_projection_envelope_trace, summarize_projection_envelope_trace
from cell_sphere_core.stage2.origin_compare import summarize_origin_mode_run, compare_origin_mode_snapshots, load_json, OriginModeSnapshot
from cell_sphere_core.stage2.origin_family import load_sensor_nodes_jsonl, build_origin_family_trace, summarize_origin_family_trace, compare_origin_family_summaries

CASES = ("translation_x_pos", "translation_x_neg")
ORIGIN_MODES = ("inner_anchor_center", "global_centroid")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--scales", type=str, default="55,384")
    p.add_argument("--seeds", type=str, default="7,8")
    p.add_argument("--t-end", type=float, default=0.09)
    p.add_argument("--dt", type=float, default=0.0011)
    p.add_argument("--translation-accel", type=float, default=85.0)
    p.add_argument("--onset-fraction", type=float, default=0.24)
    p.add_argument("--duration-fraction", type=float, default=0.42)
    p.add_argument("--sigma", type=float, default=0.85)
    p.add_argument("--origin-memory-lambda", type=float, default=0.22)
    p.add_argument("--outdir", type=str, default="outputs/origin_family_prototype_v156")
    return p.parse_args()


def _base_config(args, num_cells:int, *, sign:float, rng_seed:int, origin_mode:str) -> GravityConfig:
    return GravityConfig(
        num_cells=num_cells,
        t_end=args.t_end,
        dt=args.dt,
        disable_gravity=True,
        sensor_record_every=max(1, int((args.t_end/args.dt)/12)),
        record_every=max(1, int((args.t_end/args.dt)/12)),
        vestibular_onset_fraction=args.onset_fraction,
        vestibular_duration_fraction=args.duration_fraction,
        vestibular_motion="translation",
        vestibular_linear_accel=args.translation_accel,
        vestibular_linear_axis="x",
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
        rng_seed=int(rng_seed),
        sensor_origin_mode=str(origin_mode),
    )


def _run_case(outdir:Path, cfg:GravityConfig, *, sigma:float, memory_lambda:float) -> dict[str,Any]:
    result = run_gravity(cfg, outdir=outdir, save_outputs=True)
    sensor_trace = load_json(outdir/'sensor_trace.json')
    process_trace = load_json(outdir/'motion_state_trace.json')
    readout_trace = load_json(outdir/'readout_trace.json')
    interface_trace = load_json(outdir/'interface_trace.json')
    envelope_trace = build_projection_envelope_trace(process_trace, readout_trace, interface_trace, sigma=sigma)
    envelope_summary = summarize_projection_envelope_trace(envelope_trace)
    snapshot = summarize_origin_mode_run(sensor_trace, process_trace, readout_trace, interface_trace, envelope_trace, origin_mode=cfg.sensor_origin_mode)
    sensor_nodes_trace = load_sensor_nodes_jsonl(outdir/'sensor_nodes.jsonl')
    origin_family_trace = build_origin_family_trace(sensor_nodes_trace, memory_lambda=memory_lambda)
    origin_family_summary = summarize_origin_family_trace(origin_family_trace)
    (outdir/'stage2_envelope_trace_v156.json').write_text(json.dumps(envelope_trace, ensure_ascii=False, indent=2), encoding='utf-8')
    (outdir/'stage2_envelope_summary_v156.json').write_text(json.dumps(envelope_summary, ensure_ascii=False, indent=2), encoding='utf-8')
    (outdir/'origin_mode_snapshot_v156.json').write_text(json.dumps(snapshot.to_dict(), ensure_ascii=False, indent=2), encoding='utf-8')
    (outdir/'origin_family_trace_v156.json').write_text(json.dumps(origin_family_trace, ensure_ascii=False, indent=2), encoding='utf-8')
    (outdir/'origin_family_summary_v156.json').write_text(json.dumps(origin_family_summary, ensure_ascii=False, indent=2), encoding='utf-8')
    return {
        'near_sphere_score': float(result.summary.get('near_sphere_score', 0.0)),
        'origin_mode_snapshot': snapshot.to_dict(),
        'origin_family_summary': origin_family_summary,
        'envelope_summary': envelope_summary,
    }


def run_suite(args)->dict[str,Any]:
    outdir=Path(args.outdir); outdir.mkdir(parents=True, exist_ok=True)
    scales=[int(v.strip()) for v in args.scales.split(',') if v.strip()]
    seeds=[int(v.strip()) for v in args.seeds.split(',') if v.strip()]
    report={'suite':'origin_family_prototype_v156','config':vars(args),'scales':{}}
    sign_map={'translation_x_pos':1.0,'translation_x_neg':-1.0}
    for num_cells in scales:
        sk=str(num_cells); report['scales'][sk]={}
        for seed in seeds:
            seed_key=f'seed_{seed}'; report['scales'][sk][seed_key]={}
            for case_name in CASES:
                case_root=outdir/f'n{num_cells}'/seed_key/case_name
                report['scales'][sk][seed_key][case_name]={'origin_modes':{}}
                for origin_mode in ORIGIN_MODES:
                    case_dir=case_root/origin_mode; case_dir.mkdir(parents=True, exist_ok=True)
                    cfg=_base_config(args,num_cells,sign=sign_map[case_name],rng_seed=seed,origin_mode=origin_mode)
                    report['scales'][sk][seed_key][case_name]['origin_modes'][origin_mode]=_run_case(case_dir,cfg,sigma=args.sigma,memory_lambda=args.origin_memory_lambda)
                base = OriginModeSnapshot(**report['scales'][sk][seed_key][case_name]['origin_modes']['inner_anchor_center']['origin_mode_snapshot'])
                alt = OriginModeSnapshot(**report['scales'][sk][seed_key][case_name]['origin_modes']['global_centroid']['origin_mode_snapshot'])
                fam_base = report['scales'][sk][seed_key][case_name]['origin_modes']['inner_anchor_center']['origin_family_summary']
                fam_alt = report['scales'][sk][seed_key][case_name]['origin_modes']['global_centroid']['origin_family_summary']
                report['scales'][sk][seed_key][case_name]['comparison']={
                    'origin_mode_comparison': compare_origin_mode_snapshots(base, alt),
                    'origin_family_comparison': compare_origin_family_summaries(fam_base, fam_alt),
                }
    report_path=outdir/'origin_family_prototype_report_v156.json'
    summary_path=outdir/'origin_family_prototype_summary_v156.json'
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    summary = {'suite': report['suite'], 'config': report['config'], 'highlights': []}
    for scale_key, scale_data in report['scales'].items():
        for seed_key, seed_data in scale_data.items():
            for case_name, case_data in seed_data.items():
                comp = case_data['comparison']
                summary['highlights'].append({
                    'scale': int(scale_key),
                    'seed': seed_key,
                    'case': case_name,
                    'process_motion_class_changed': comp['origin_mode_comparison']['process_motion_class_changed'],
                    'readout_class_changed': comp['origin_mode_comparison']['readout_class_changed'],
                    'alignment_gap_delta': comp['origin_mode_comparison']['alignment_gap_delta'],
                    'chart_information_gap_delta': comp['origin_family_comparison']['chart_information_gap_delta'],
                    'confidence_delta': comp['origin_family_comparison']['confidence_delta'],
                })
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    report['report_path']=str(report_path)
    report['summary_path']=str(summary_path)
    return report


if __name__=='__main__':
    args=parse_args(); report=run_suite(args); print(f'输出目录: {args.outdir}'); print(f'协议报告: {report["report_path"]}')
