from __future__ import annotations
import json
from pathlib import Path
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run
OUTDIR = Path('outputs')

def main() -> None:
    simulator = Stage2BranchSimulator(); OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v212_sidecar_drive_store.sqlite'; cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        sidecar = result['sidecar_probe']; drive = sidecar['drive_package_probe']
        cases[name] = {'semantic_label': result['semantic_projection']['semantic_label'],'drive_family': drive['package']['drive_family'],'replayed_semantic': drive['replayed_semantic']['semantic_label'],'semantic_reactivation_match_score': drive['semantic_reactivation_match_score'],'matched': drive['matched'],'release_mode': result['stage2_scaling_gate']['release_mode'],'simple_work_summary': result['simple_work_summary']}
    payload = {'version':'v212','db_path':str(db_path),'plain_language_overview':{'what_we_are_doing':'用与正向过程同型的 forward-matched 数值驱动包，在隔离沙箱里从底层重放，检查 Stage-2 是否会重新激活成选取的类语义。','what_we_are_not_doing':'不做随机牵引点场，不给 Stage-1 或 Stage-2 自主能动性，也不做纯文本对账。'},'cases':cases}
    out = OUTDIR / 'stage2_sidecar_drive_summary_v212.json'; out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8'); print(json.dumps(payload, indent=2, ensure_ascii=False))

if __name__ == '__main__':
    main()
