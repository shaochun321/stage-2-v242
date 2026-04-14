from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v205_information_chain_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        cases[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'governance_projection': result['stage2_governance']['governed_semantic_projection']['governance_projection'],
            'information_chain_status': result['information_chain_alignment']['status'],
            'alignment_score': result['information_chain_alignment']['alignment_score'],
            'material_operator_projection': result['material_operator_carrier']['operator_projection'],
            'operator_alignment_score': result['material_operator_carrier']['operator_alignment_score'],
            'parallel_resolution_summary': result['parallel_resolution_summary'],
        }
    payload = {'version': 'v205', 'db_path': str(db_path), 'cases': cases}
    out = OUTDIR / 'stage2_information_chain_parallel_execution_summary_v205.json'
    out.write_text(json.dumps(payload, indent=2), encoding='utf-8')
    print(json.dumps(payload, indent=2))


if __name__ == '__main__':
    main()
