from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v218_unified_trajectory_binding_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        binding = result['trajectory_standard_binding']
        cases[name] = {
            'release_mode': result['stage2_scaling_gate']['release_mode'],
            'release_tier': result['stage2_scaling_gate']['release_tier'],
            'trajectory_binding': binding,
            'primary_issue_board': result['construction_focus_guard']['primary_issue_board'],
        }
    payload = {
        'version': 'v218',
        'db_path': str(db_path),
        'plain_language_overview': {
            'what_we_are_doing': '把统一整轨语义标准直接绑到放行门和主问题板上，让整轨承载要求不再只停留在标准文本里。',
            'what_we_are_not_doing': '不让瞬时捷径单独换来放行，也不把统一标准拆成两套并列标准。',
        },
        'cases': cases,
    }
    out = OUTDIR / 'stage2_unified_trajectory_binding_summary_v218.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
