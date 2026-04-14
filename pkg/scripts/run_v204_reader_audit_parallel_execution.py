from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v204_reader_audit_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        gov = result['stage2_governance']
        cases[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'governance_projection': gov['governed_semantic_projection']['governance_projection'],
            'promotion_allowed': gov['promotion_allowed'],
            'carrier_authority': gov['governed_meta_neural_system']['carrier_authority'],
            'reader_contract_satisfied': gov['governed_meta_neural_system']['reader_contract_satisfied'],
            'audit_holds': gov['audit_snapshot']['holds'],
            'parallel_resolution_summary': result['parallel_resolution_summary'],
        }
    payload = {'version': 'v204', 'db_path': str(db_path), 'cases': cases}
    out = OUTDIR / 'stage2_reader_audit_parallel_execution_summary_v204.json'
    out.write_text(json.dumps(payload, indent=2), encoding='utf-8')
    print(json.dumps(payload, indent=2))


if __name__ == '__main__':
    main()
