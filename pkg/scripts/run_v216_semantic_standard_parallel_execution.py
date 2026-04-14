
from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v216_semantic_standard_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        cand = result['semantic_standard_candidate']
        cases[name] = {
            'governed_issue_language': cand['governed_issue_language'],
            'scores': cand['scores'],
            'regime_assessment': cand['regime_assessment'],
            'whole_edition_review': cand['whole_edition_review'],
        }
    payload = {
        'version': 'v216',
        'db_path': str(db_path),
        'plain_language_overview': {
            'what_we_are_doing': '判断旧语义为什么在部分 case 仍然有效：是因为瞬时读和整轨读接近，还是因为 hard state 需要整轨历史定义。',
            'what_we_are_not_doing': '不做局部语义补丁；任何标准修改都只作为整版候选，且仍待 reader/audit 审查。',
        },
        'cases': cases,
    }
    out = OUTDIR / 'stage2_semantic_standard_summary_v216.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
