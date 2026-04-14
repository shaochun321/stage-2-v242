from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v206_guided_continuation_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        cases[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'governance_projection': result['stage2_governance']['governed_semantic_projection']['governance_projection'],
            'information_chain_status': result['information_chain_alignment']['status'],
            'alignment_score': result['information_chain_alignment']['alignment_score'],
            'backfill_mode': result['information_chain_backfill']['continuation_mode'],
            'backfill_task_count': result['information_chain_backfill']['task_count'],
            'material_operator_projection': result['material_operator_carrier']['operator_projection'],
            'operator_alignment_score': result['material_operator_carrier']['operator_alignment_score'],
            'simple_work_summary': result['simple_work_summary'],
            'parallel_resolution_summary': result['parallel_resolution_summary'],
        }
    payload = {
        'version': 'v206',
        'db_path': str(db_path),
        'plain_language_overview': {
            'what_we_are_doing': '先保证主线不坏，再把信息链缺口拆成小包并行补齐，同时让 Stage-2 继续作为受约束的承载层前进。',
            'what_stage2_is_not_allowed_to_do': 'Stage-2 不能绕开读取器和审计系统自作主张。',
        },
        'cases': cases,
    }
    out = OUTDIR / 'stage2_guided_continuation_summary_v206.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
