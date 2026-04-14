from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.semantic_chain_archive import build_semantic_chain_archive, record_semantic_chain_archive
from cell_sphere_core.stage2.semantic_family_surface import build_semantic_family_surface
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path("outputs")


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / "v222_semantic_family_surface_store.sqlite"
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        cases[name] = {
            "semantic_label": result["semantic_projection"]["semantic_label"],
            "family_surface_summary": result["semantic_family_surface"]["summary"],
            "trajectory_release": result["trajectory_release_binding"],
            "primary_issue_board": result["construction_focus_guard"]["primary_issue_board"],
        }
    archive = build_semantic_chain_archive()
    surface = build_semantic_family_surface()
    archive_db_path = OUTDIR / "v222_semantic_chain_archive.sqlite"
    record_semantic_chain_archive(archive_db_path, archive)
    archive_json = OUTDIR / "semantic_chain_archive_v222.json"
    archive_json.write_text(json.dumps(archive, indent=2, ensure_ascii=False), encoding="utf-8")
    surface_json = OUTDIR / "semantic_family_surface_v222.json"
    surface_json.write_text(json.dumps(surface, indent=2, ensure_ascii=False), encoding="utf-8")
    payload = {
        "version": "v222",
        "db_path": str(db_path),
        "archive_db_path": str(archive_db_path),
        "archive_json_path": str(archive_json),
        "surface_json_path": str(surface_json),
        "plain_language_overview": {
            "what_we_are_doing": "把 O_k / P_k / R_k / T_k 的语义链档案，再补上一层矩阵式家族表面，记录家族关系和相对完整的结构信息。",
            "what_we_are_not_doing": "不把流型/流面当成新本体，也不替代底层 registry。"
        },
        "archive_summary": archive["summary"],
        "family_surface_summary": surface["summary"],
        "cases": cases,
    }
    out = OUTDIR / "stage2_semantic_family_surface_summary_v222.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
