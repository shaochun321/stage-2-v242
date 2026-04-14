from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v214_description_alignment_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        aligned = result['description_alignment']
        cases[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'best_descriptor': result['description_search']['best_model']['dominant_descriptor'],
            'issue_board_label': aligned['issue_board_label'],
            'promotion_lane': aligned['promotion_lane'],
            'reader_phrase': aligned['reader_phrase'],
            'audit_phrase': aligned['audit_phrase'],
            'plain_summary': aligned['plain_summary'],
        }
    payload = {
        'version': 'v214',
        'db_path': str(db_path),
        'plain_language_overview': {
            'what_we_are_doing': '把多种子、多模型得到的稳定描述翻译成 reader/audit 能使用的问题语言，但不把 sidecar 当成语义权威。',
            'what_we_are_not_doing': '不让描述搜索直接升级成新语义层，也不让 sidecar 绕开 reader/audit 治理。',
        },
        'cases': cases,
    }
    out = OUTDIR / 'stage2_description_alignment_summary_v214.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
