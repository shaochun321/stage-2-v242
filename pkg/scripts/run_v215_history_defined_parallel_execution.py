from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v215_history_defined_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        hist = result['history_defined_probe']
        cases[name] = {
            'target_semantic_label': hist['target_semantic_label'],
            'forward_score': hist['forward_replay']['semantic_reactivation_match_score'],
            'history_score': hist['history_replay']['semantic_reactivation_match_score'],
            'forward_label': hist['forward_replay']['replayed_semantic_label'],
            'history_label': hist['history_replay']['replayed_semantic']['semantic_label'],
            'history_dependence_suspected': hist['history_dependence_suspected'],
            'history_components': hist['history_components'],
            'semantic_standard_review': hist['semantic_standard_review'],
        }
    payload = {
        'version': 'v215',
        'db_path': str(db_path),
        'plain_language_overview': {
            'what_we_are_doing': '验证 hard state 是否更像历史态：比较普通驱动重放和历史增强重放，而不是立刻改语义标准。',
            'what_we_are_not_doing': '不让 sidecar 自动重定义语义，也不把描述层当成因果解释的替代品。',
        },
        'cases': cases,
    }
    out = OUTDIR / 'stage2_history_defined_summary_v215.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
