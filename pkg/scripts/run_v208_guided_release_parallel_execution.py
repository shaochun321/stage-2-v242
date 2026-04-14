from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v208_guided_release_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        gate = result['stage2_scaling_gate']
        cases[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'information_chain_status': result['information_chain_alignment']['status'],
            'backfill_mode': result['information_chain_backfill']['continuation_mode'],
            'backfill_task_count': result['information_chain_backfill']['task_count'],
            'release_mode': gate['release_mode'],
            'release_tier': gate['release_tier'],
            'growth_budget': gate['stage2_growth_budget'],
            'budget_band': gate['budget_band'],
            'allowed_parallel_operator_units': gate['allowed_parallel_operator_units'],
            'allowed_recursive_depth_delta': gate['allowed_recursive_depth_delta'],
            'blockers': gate['blockers'],
            'material_operator_projection': result['material_operator_carrier']['operator_projection'],
            'simple_work_summary': result['simple_work_summary'],
            'parallel_resolution_summary': result['parallel_resolution_summary'],
        }
    payload = {
        'version': 'v208',
        'db_path': str(db_path),
        'plain_language_overview': {
            'what_we_are_doing': '把 Stage-2 的放行闸门细化成预算档位，让系统知道现在是该停、该小步继续，还是可以再放大半步。',
            'why_this_matters': '这样细碎问题会先决定放行台阶，而不是重新长成新主线。',
        },
        'cases': cases,
    }
    out = OUTDIR / 'stage2_guided_release_summary_v208.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
