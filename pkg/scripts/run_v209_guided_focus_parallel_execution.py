from __future__ import annotations
import json
from pathlib import Path
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run
OUTDIR = Path('outputs')

def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v209_guided_focus_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        gate = result['stage2_scaling_gate']
        focus = result['construction_focus_guard']
        cases[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'information_chain_status': result['information_chain_alignment']['status'],
            'release_mode': gate['release_mode'],
            'release_tier': gate['release_tier'],
            'growth_budget': gate['stage2_growth_budget'],
            'material_operator_projection': result['material_operator_carrier']['operator_projection'],
            'dominant_driver': focus['dominant_driver'],
            'primary_issue_board': focus['primary_issue_board'],
            'supportive_repair_share': focus['supportive_repair_share'],
            'self_repair_clamped': focus['self_repair_clamped'],
            'allowed_supportive_repairs_per_cycle': focus['allowed_supportive_repairs_per_cycle'],
            'release_upgrade_path': focus['release_upgrade_path'],
            'simple_work_summary': result['simple_work_summary'],
            'parallel_resolution_summary': result['parallel_resolution_summary'],
        }
    payload = {'version':'v209','db_path':str(db_path),'plain_language_overview':{'what_we_are_doing':'继续推进项目，但把项目重心重新压回信息链、reader/audit 约束和 Stage-2 物质承载。','what_we_are_not_doing':'不把项目变成一个靠自修复机制自己往前滚的系统。'},'cases':cases}
    out = OUTDIR / 'stage2_guided_focus_summary_v209.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))
if __name__ == '__main__':
    main()
