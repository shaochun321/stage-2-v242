from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v219_trajectory_backfill_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        cases[name] = {
            'release_mode': result['stage2_scaling_gate']['release_mode'],
            'release_tier': result['stage2_scaling_gate']['release_tier'],
            'trajectory_binding': result['trajectory_standard_binding'],
            'trajectory_backfill_binding': result['trajectory_backfill_binding'],
            'primary_issue_board': result['construction_focus_guard']['primary_issue_board'],
        }
    payload = {
        'version': 'v219',
        'db_path': str(db_path),
        'plain_language_overview': {
            'what_we_are_doing': '把统一整轨标准继续往前推进到具体 backfill 义务上，让复杂 case 不只是被判断为整轨必需，还必须明确绑定到要补的底层、readout、protocol 信息链缺口。',
            'what_we_are_not_doing': '不把整轨要求停在抽象标准里，也不让泛泛的对齐提升替代复杂 case 需要补的具体链路。',
        },
        'cases': cases,
    }
    out = OUTDIR / 'stage2_trajectory_backfill_summary_v219.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
