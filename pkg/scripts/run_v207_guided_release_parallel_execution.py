from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v207_guided_release_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        cases[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'information_chain_status': result['information_chain_alignment']['status'],
            'backfill_mode': result['information_chain_backfill']['continuation_mode'],
            'backfill_task_count': result['information_chain_backfill']['task_count'],
            'stage2_release_mode': result['stage2_scaling_gate']['release_mode'],
            'growth_budget': result['stage2_scaling_gate']['stage2_growth_budget'],
            'blockers': result['stage2_scaling_gate']['blockers'],
            'material_operator_projection': result['material_operator_carrier']['operator_projection'],
            'simple_work_summary': result['simple_work_summary'],
            'parallel_resolution_summary': result['parallel_resolution_summary'],
        }
    payload = {
        'version': 'v207',
        'db_path': str(db_path),
        'plain_language_overview': {
            'what_we_are_doing': '先把信息链缺口排优先级，再决定 Stage-2 只能小步前进还是可以小幅放大。',
            'what_stage2_is_not_allowed_to_do': 'Stage-2 不能在读取器、审计层和信息链未达标时自行扩张。',
        },
        'cases': cases,
    }
    out = OUTDIR / 'stage2_guided_release_summary_v207.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
