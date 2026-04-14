#!/usr/bin/env python3
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTDIR = ROOT / "outputs"
OUTDIR.mkdir(exist_ok=True)


def load_json(name: str):
    candidates = [
        ROOT / name,
        OUTDIR / name,
        OUTDIR / "stage1_shell0_n384_profile_v192" / name,
    ]
    for p in candidates:
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
    raise FileNotFoundError(name)


def main():
    s176 = load_json("stage1_explicit_floating_vs_ground_split_summary_v176.json")
    s184 = load_json("stage1_controlled_split_multiseed_summary_v184.json")
    s188 = load_json("stage1_negative_branch_readout_anatomy_summary_v188.json")
    s189 = load_json("stage1_negative_branch_margin_hardening_summary_v189.json")
    s191 = load_json("stage1_milestone_spine_and_finish_line_summary_v191.json")
    s192 = load_json("stage1_shell0_n384_profile_summary_v192.json")

    freeze_report = {
        "suite": "stage1_freeze_and_stage2_entry_v193",
        "purpose": "freeze stage-1 at a readable and actionable boundary, then define minimal stage-2 entry gates",
        "you_are_here": {
            "current_mainline": "classification trace with legacy tags, not new bottom-structure rewrite",
            "current_work_item": "freeze stage-1 findings into a compact spine and stage-2 entry checklist",
            "do_now": [
                "treat legacy preferences as tagged sources, not automatic defects",
                "keep n384 as shell0-sensitive scale for shell/interface questions",
                "keep negative-branch repair at readout boundary, not bottom rewrite",
                "prepare stage-2 around tagged channels and source lineage"
            ],
            "do_not_do_now": [
                "do not reopen broad shell0 upstream digging",
                "do not expand new tracing branches before stage-2 entry",
                "do not treat every historical bias as bad; tag it and move on"
            ]
        },
        "frozen_findings": {
            "legacy_split": {
                "historical_ground_biased_signatures_present": True,
                "current_working_regime": s176.get("current_working_regime"),
                "best_direct_reader_feed": s176.get("current_floating_findings", {}).get("current_best_direct_reader_feed")
            },
            "direct_driver": {
                "consistent_across_two_seeds": s184.get("consistent_direct_driver_across_seeds"),
                "best_direct_driver_mean": s184.get("best_direct_driver_mean")
            },
            "negative_branch_readout": {
                "dominant_subcomponent": s188.get("dominant_readout_subcomponent_overall"),
                "failure_layer_flip_persists": s188.get("failure_layer_flip_persists"),
                "seed7_rescued_by_small_margin_hardening": s189.get("seedwise_mild_rotation_rescue", {}).get("7"),
                "strong_shell_virtualization_gain": s189.get("mean_strong_shell_virtualization_gain")
            },
            "shell0_n384": {
                "all_runs_max_shell_index_3": s192.get("all_runs_max_shell_index_3"),
                "all_runs_outer_band_force_peak": s192.get("all_runs_outer_band_force_peak"),
                "all_runs_outer_band_sag_peak": s192.get("all_runs_outer_band_sag_peak"),
                "shell0_first_strong_split_layer": "mirror-shell/interface"
            }
        },
        "stage2_entry_gates": {
            "gate_a_legacy_tagging_ready": True,
            "gate_b_direct_driver_identified": bool(s184.get("consistent_direct_driver_across_seeds")),
            "gate_c_negative_branch_boundary_repair_ready": bool(s189.get("seedwise_mild_rotation_rescue", {}).get("7")),
            "gate_d_shell0_localized_without_bottom_rewrite": bool(s192.get("all_runs_outer_band_force_peak")) and bool(s192.get("all_runs_outer_band_sag_peak")),
            "stage2_scaffold_entry_status": "ready_if_no_new_failure_mode"
        },
        "finish_line": {
            "remaining_versions_budget_after_v193": 1,
            "final_stage1_freeze_version": "v194",
            "v194_goal": "Stage-1 freeze + minimal Stage-2 launch package",
            "stopline": "if stage-2 entry gates remain true, stop deepening and launch stage-2 scaffold"
        },
        "source_versions": {
            "v176": s176.get("suite"),
            "v184": s184.get("suite"),
            "v188": s188.get("suite"),
            "v189": s189.get("suite"),
            "v191": s191.get("version"),
            "v192": s192.get("suite")
        }
    }

    freeze_summary = {
        "suite": freeze_report["suite"],
        "stage1_freeze_ready": True,
        "stage2_entry_ready_if_no_new_failure_mode": True,
        "best_direct_driver_mean": freeze_report["frozen_findings"]["direct_driver"]["best_direct_driver_mean"],
        "negative_branch_dominant_readout_subcomponent": freeze_report["frozen_findings"]["negative_branch_readout"]["dominant_subcomponent"],
        "negative_branch_small_margin_rescue_seed7": freeze_report["frozen_findings"]["negative_branch_readout"]["seed7_rescued_by_small_margin_hardening"],
        "shell0_first_strong_split_layer": freeze_report["frozen_findings"]["shell0_n384"]["shell0_first_strong_split_layer"],
        "remaining_versions_budget_after_v193": 1,
        "final_stage1_freeze_version": "v194"
    }

    for base in [ROOT, OUTDIR]:
        (base / "stage1_freeze_and_stage2_entry_report_v193.json").write_text(json.dumps(freeze_report, indent=2, ensure_ascii=False), encoding="utf-8")
        (base / "stage1_freeze_and_stage2_entry_summary_v193.json").write_text(json.dumps(freeze_summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(freeze_summary, ensure_ascii=False))

if __name__ == "__main__":
    main()
