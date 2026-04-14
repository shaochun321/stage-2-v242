from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.semantic_chain_archive import build_semantic_chain_archive, record_semantic_chain_archive
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v221_semantic_chain_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        cases[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'trajectory_release': result['trajectory_release_binding'],
            'semantic_chain_archive_summary': result['semantic_chain_archive']['summary'],
            'primary_issue_board': result['construction_focus_guard']['primary_issue_board'],
        }
    archive = build_semantic_chain_archive()
    archive_db_path = OUTDIR / 'v221_semantic_chain_archive.sqlite'
    record_semantic_chain_archive(archive_db_path, archive)
    archive_json = OUTDIR / 'semantic_chain_archive_v221.json'
    archive_json.write_text(json.dumps(archive, indent=2, ensure_ascii=False), encoding='utf-8')
    payload = {
        'version': 'v221',
        'db_path': str(db_path),
        'archive_db_path': str(archive_db_path),
        'archive_json_path': str(archive_json),
        'plain_language_overview': {
            'what_we_are_doing': '把 O_k / P_k / R_k / T_k 当成语义链条做跨版本详细档案，确保任何符号都不会无痕消失。',
            'what_we_are_not_doing': '不继续扩新层，也不把档案工作变成新的主线深挖。',
        },
        'archive_summary': archive['summary'],
        'cases': cases,
    }
    out = OUTDIR / 'stage2_semantic_chain_summary_v221.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
