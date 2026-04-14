from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v217_unified_semantic_standard_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        cand = result['semantic_standard_candidate']
        cases[name] = {
            'governed_issue_language': cand['governed_issue_language'],
            'regime_assessment': cand['regime_assessment'],
            'scores': cand['scores'],
            'trajectory_capacity': cand['trajectory_capacity'],
            'snapshot_shortcut': cand['snapshot_shortcut'],
            'whole_edition_review': cand['whole_edition_review'],
        }
    payload = {
        'version': 'v217',
        'db_path': str(db_path),
        'plain_language_overview': {
            'what_we_are_doing': '把语义标准统一为整轨受控投影，并只在整轨与瞬时高度收敛时把瞬时判别当作节省算力的捷径。',
            'what_we_are_not_doing': '不再把瞬时判别当作另一套独立标准，也不允许局部语义补丁取代整版标准。',
        },
        'cases': cases,
    }
    out = OUTDIR / 'stage2_unified_semantic_standard_summary_v217.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
