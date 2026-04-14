from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.semantic_chain_archive import build_semantic_chain_archive
from cell_sphere_core.stage2.semantic_family_surface import build_semantic_family_surface

OUTDIR = Path("outputs")


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    sim = Stage2BranchSimulator()
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = sim.run(stimulus, steps=4, stimulus_name=name)
        cases[name] = {
            "semantic_label": result["semantic_projection"]["semantic_label"],
            "trajectory_subject_record": result["trajectory_subject_record"],
            "trajectory_subject_formalization": result["trajectory_subject_formalization"],
            "release_mode": result["stage2_scaling_gate"]["release_mode"],
            "focus": result["construction_focus_guard"]["dominant_driver"],
        }
    archive = build_semantic_chain_archive()
    surface = build_semantic_family_surface()
    out = {
        "version": "v225",
        "plain_language_overview": {
            "what_we_are_doing": "承认整轨主体记录在严格几何对应到来前仍然会不够清楚，但把这种不清楚正式记成受约束、可追踪的问题。",
            "why_now": "避免把主体记录的近似状态误写成已经完成。",
        },
        "archive_summary": archive["summary"],
        "family_surface_summary": surface["summary"],
        "cases": cases,
    }
    out_path = OUTDIR / "stage2_trajectory_subject_formalization_summary_v225.json"
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
