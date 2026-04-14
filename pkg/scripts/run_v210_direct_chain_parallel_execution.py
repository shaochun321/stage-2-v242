from __future__ import annotations
import json
from pathlib import Path
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run
OUTDIR = Path('outputs')

def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v210_direct_chain_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        direct_chain = result['direct_chain_contract']
        gate = result['stage2_scaling_gate']
        focus = result['construction_focus_guard']
        cases[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'direct_chain_status': direct_chain['status'],
            'chain_alignment_score': direct_chain['chain_alignment_score'],
            'correspondence_coverage': direct_chain['correspondence_coverage'],
            'operator_binding_ratio': direct_chain['operator_binding_ratio'],
            'blockers': direct_chain['blockers'],
            'release_mode': gate['release_mode'],
            'release_tier': gate['release_tier'],
            'dominant_driver': focus['dominant_driver'],
            'primary_issue_board': focus['primary_issue_board'],
            'simple_work_summary': result['simple_work_summary'],
            'parallel_resolution_summary': result['parallel_resolution_summary'],
        }
    payload = {'version':'v210','db_path':str(db_path),'plain_language_overview':{'what_we_are_doing':'把 Stage-1 底层到 Stage-2 承载层的直达链路讲清楚，并继续并行处理细碎问题。','what_we_are_not_doing':'不把 Stage-2 变成独立语义体，也不让修复机制抢走项目中心。'},'cases':cases}
    out = OUTDIR / 'stage2_direct_chain_summary_v210.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))
if __name__ == '__main__':
    main()
