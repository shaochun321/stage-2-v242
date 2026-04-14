from __future__ import annotations
import json
from pathlib import Path
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run
OUTDIR = Path('outputs')

def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v211_sidecar_probe_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        sidecar = result['sidecar_probe']
        chain = result['direct_chain_contract']
        focus = result['construction_focus_guard']
        cases[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'direct_chain_status': chain['status'],
            'behavior_probe': sidecar['behavior_probe'],
            'masking_fragility': sidecar['masking_probe']['fragility_score'],
            'release_mode': result['stage2_scaling_gate']['release_mode'],
            'dominant_driver': focus['dominant_driver'],
            'simple_work_summary': result['simple_work_summary'],
        }
    payload = {
        'version':'v211',
        'db_path':str(db_path),
        'plain_language_overview':{
            'what_we_are_doing':'做一个独立的验证台：用隔离驱动看 Stage-2 当前状态是否对应行为，用遮蔽实验看 Stage-2 依赖哪些底层通道。',
            'what_we_are_not_doing':'不让 Stage-1 或 Stage-2 获得自主能动性，也不把它做成纯文本对账。'
        },
        'cases':cases
    }
    out = OUTDIR / 'stage2_sidecar_probe_summary_v211.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))

if __name__ == '__main__':
    main()
