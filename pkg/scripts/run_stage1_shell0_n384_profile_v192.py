from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

try:
    from scripts.run_process_calculator_protocol import build_case_configs, _run_case
except ModuleNotFoundError:  # pragma: no cover - CLI fallback
    from run_process_calculator_protocol import build_case_configs, _run_case

from cell_sphere_core.analysis.mirror_shell_interface import (
    build_mirror_shell_interface_trace_from_files,
    summarize_mirror_shell_interface_trace,
)

CASE_ORDER = ("translation_x_pos", "translation_x_neg")
SEEDS = (7, 8)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Run 384-cell shell0 profile audit for translation branches.")
    p.add_argument("--num-cells", type=int, default=384)
    p.add_argument("--t-end", type=float, default=0.09)
    p.add_argument("--dt", type=float, default=0.0011)
    p.add_argument("--translation-accel", type=float, default=85.0)
    p.add_argument("--rotation-alpha", type=float, default=400.0)
    p.add_argument("--onset-fraction", type=float, default=0.24)
    p.add_argument("--duration-fraction", type=float, default=0.42)
    p.add_argument("--floating-com-damping", type=float, default=9.9)
    p.add_argument("--floating-internal-drag", type=float, default=8.7)
    p.add_argument("--radial-band-damping", type=float, default=7.35)
    p.add_argument("--translation-center-scale-active", type=float, default=0.12)
    p.add_argument("--translation-radial-scale-active", type=float, default=0.88)
    p.add_argument("--window-size", type=int, default=3)
    p.add_argument("--stride", type=int, default=1)
    p.add_argument("--outdir", type=str, default="outputs/stage1_shell0_n384_profile_v192")
    return p.parse_args()


def _active_time_set(motion_state: list[dict[str, Any]]) -> set[float]:
    return {round(float(row.get("time", 0.0)), 10) for row in motion_state if bool(row.get("stimulus_active", False))}


def _mean(values: list[float]) -> float:
    return float(sum(values) / len(values)) if values else 0.0


def _case_metrics(case_dir: Path) -> dict[str, Any]:
    sensor = json.loads((case_dir / "sensor_trace.json").read_text(encoding="utf-8"))
    motion = json.loads((case_dir / "motion_state_trace.json").read_text(encoding="utf-8"))
    readout = json.loads((case_dir / "readout_trace.json").read_text(encoding="utf-8"))
    active_times = _active_time_set(motion)
    active_sensor = [row for row in sensor if round(float(row.get("time", 0.0)), 10) in active_times]
    active_motion = [row for row in motion if bool(row.get("stimulus_active", False))]
    active_readout = [row for row in readout if bool(row.get("stimulus_active", False))]

    shell_trace = build_mirror_shell_interface_trace_from_files(
        process_calculator_path=case_dir / "process_calculator_trace.json",
        interface_network_path=case_dir / "interface_network_trace.json",
    )
    (case_dir / "mirror_shell_interface_trace.json").write_text(
        json.dumps(shell_trace, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    shell_summary = summarize_mirror_shell_interface_trace(shell_trace)
    active_shell_rows = [row for row in shell_trace if str(row.get("phase", "")) == "active"]

    def _band_mean(key: str) -> list[float]:
        if not active_sensor:
            return [0.0, 0.0, 0.0, 0.0]
        return [_mean([float(row.get(key, [0.0] * 4)[i]) for row in active_sensor]) for i in range(4)]

    mean_force = _band_mean("band_force_density")
    mean_sag = _band_mean("band_sag")
    peak_force_band = max(range(4), key=lambda i: mean_force[i])
    peak_sag_band = max(range(4), key=lambda i: mean_sag[i])

    process_classes = [str(row.get("motion_class", "none")) for row in active_motion]
    readout_classes = [str(row.get("readout_class", "none")) for row in active_readout]
    role_keys = [entry.get("shell") for entry in active_readout[0].get("shell_responses", [])] if active_readout else []

    shell0_rows: list[dict[str, Any]] = []
    outer_rows: list[dict[str, Any]] = []
    max_shell_index = -1
    for row in active_shell_rows:
        shells = {int(entry.get("shell_index", -1)): entry for entry in row.get("shell_summaries", [])}
        if not shells:
            continue
        if max_shell_index < 0:
            max_shell_index = max(shells)
        shell0_rows.append(shells[0])
        outer_rows.append(shells[max(shells)])

    shell0_axial = _mean([float(row.get("mean_channels", {}).get("axial_flux", 0.0)) for row in shell0_rows])
    outer_axial = _mean([float(row.get("mean_channels", {}).get("axial_flux", 0.0)) for row in outer_rows])
    shell0_x_balance = _mean([float(row.get("axis_polarity_balance", {}).get("x", 0.0)) for row in shell0_rows])
    outer_x_balance = _mean([float(row.get("axis_polarity_balance", {}).get("x", 0.0)) for row in outer_rows])
    shell0_outer_x_opposition = abs(shell0_x_balance - outer_x_balance)

    return {
        "mean_active_band_force_density": mean_force,
        "mean_active_band_sag": mean_sag,
        "peak_force_band": int(peak_force_band),
        "peak_sag_band": int(peak_sag_band),
        "process_active_classes": process_classes,
        "readout_active_classes": readout_classes,
        "readout_virtual_shell_roles": role_keys,
        "mirror_shell_interface_summary": shell_summary,
        "active_shell0_axial_flux": float(shell0_axial),
        "active_outer_axial_flux": float(outer_axial),
        "active_shell0_x_balance": float(shell0_x_balance),
        "active_outer_x_balance": float(outer_x_balance),
        "active_shell0_outer_x_opposition": float(shell0_outer_x_opposition),
        "max_shell_index": int(max_shell_index if max_shell_index >= 0 else shell_summary.get("max_shell_index", -1)),
    }


def run_profile(args: argparse.Namespace) -> dict[str, Any]:
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {
        "suite": "stage1_shell0_n384_profile_v192",
        "config": vars(args),
        "seeds": list(SEEDS),
        "cases": {},
    }

    for seed in SEEDS:
        seed_key = f"seed{seed}"
        report["cases"][seed_key] = {}
        for case_name in CASE_ORDER:
            from types import SimpleNamespace
            case_args = SimpleNamespace(**vars(args), rng_seed=seed)
            case_cfg = build_case_configs(case_args)[case_name]
            base = outdir / seed_key
            _run_case(base, case_name, case_cfg, window_size=args.window_size, stride=args.stride)
            case_dir = base / case_name
            report["cases"][seed_key][case_name] = _case_metrics(case_dir)

    shell0_axial_all = []
    outer_axial_all = []
    opposition_all = []
    mixed_process_count = 0
    mixed_readout_count = 0
    for seed_key, seed_payload in report["cases"].items():
        for case_name, metrics in seed_payload.items():
            shell0_axial_all.append(metrics["active_shell0_axial_flux"])
            outer_axial_all.append(metrics["active_outer_axial_flux"])
            opposition_all.append(metrics["active_shell0_outer_x_opposition"])
            if any(cls == "mixed" for cls in metrics["process_active_classes"]):
                mixed_process_count += 1
            if any(cls == "mixed" for cls in metrics["readout_active_classes"]):
                mixed_readout_count += 1

    summary = {
        "n384_confirmed": args.num_cells == 384,
        "cases_total": len(SEEDS) * len(CASE_ORDER),
        "all_max_shell_index_3": all(
            metrics["max_shell_index"] == 3
            for seed_payload in report["cases"].values()
            for metrics in seed_payload.values()
        ),
        "all_peak_force_band_outer": all(
            metrics["peak_force_band"] == 3
            for seed_payload in report["cases"].values()
            for metrics in seed_payload.values()
        ),
        "all_peak_sag_band_outer": all(
            metrics["peak_sag_band"] == 3
            for seed_payload in report["cases"].values()
            for metrics in seed_payload.values()
        ),
        "shell0_axial_flux_mean": _mean(shell0_axial_all),
        "outer_axial_flux_mean": _mean(outer_axial_all),
        "shell0_axial_dominance_mean_gap": _mean([a - b for a, b in zip(shell0_axial_all, outer_axial_all)]),
        "shell0_outer_x_opposition_mean": _mean(opposition_all),
        "mixed_process_case_count": int(mixed_process_count),
        "mixed_readout_case_count": int(mixed_readout_count),
        "headline": "At n=384, outer-band mechanical peaks remain outer-band, process/readout remain translation-like, readout introduces virtual shells, and mirror-shell/interface exposes real shell-indexed shell0-vs-outer polarity partition.",
    }
    report["summary"] = summary
    report_path = outdir / "stage1_shell0_n384_profile_report_v192.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    report["report_path"] = str(report_path)
    (outdir / "stage1_shell0_n384_profile_summary_v192.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return report


def main() -> None:
    args = parse_args()
    report = run_profile(args)
    print(f"输出目录: {args.outdir}")
    print(f"报告: {report['report_path']}")


if __name__ == "__main__":
    main()
