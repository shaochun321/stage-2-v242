from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v220_trajectory_release_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        cases[name] = {
            'release_mode': result['stage2_scaling_gate']['release_mode'],
            'release_tier': result['stage2_scaling_gate']['release_tier'],
            'trajectory_binding': result['trajectory_standard_binding'],
            'trajectory_backfill_binding': result['trajectory_backfill_binding'],
            'trajectory_release_binding': result['trajectory_release_binding'],
            'primary_issue_board': result['construction_focus_guard']['primary_issue_board'],
        }
    payload = {
        'version': 'v220',
        'db_path': str(db_path),
        'plain_language_overview': {
            'what_we_are_doing': '把整轨必需 case 的 backfill 进度直接绑到 release 升级条件上，让复杂 case 不能只靠总体 alignment 往前走。',
            'what_we_are_not_doing': '不把 release 升级继续停在抽象 tier 上，也不因为描述稳定就越过 required axes 的实际 backfill 进度。',
        },
        'cases': cases,
    }
    out = OUTDIR / 'stage2_trajectory_release_summary_v220.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
