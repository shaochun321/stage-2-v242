from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v213_description_search_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        desc = result['description_search']
        cases[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'replayed_semantic_label': desc['replayed_semantic_label'],
            'best_model': desc['best_model'],
            'description_stable': desc['description_stable'],
            'model_family_disagreement': desc['model_family_disagreement'],
            'plain_summary': desc['plain_summary'],
        }
    payload = {
        'version': 'v213',
        'db_path': str(db_path),
        'plain_language_overview': {
            'what_we_are_doing': '并行使用不同种子和数理模型，寻找更稳定地描述 hard case 的方式。',
            'what_we_are_not_doing': '不把描述搜索当成语义权威，不让它替代 reader/audit，也不让它变成新的主线层。',
        },
        'cases': cases,
    }
    out = OUTDIR / 'stage2_description_search_summary_v213.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
