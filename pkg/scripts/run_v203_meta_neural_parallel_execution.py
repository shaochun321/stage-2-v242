from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v203_meta_neural_store.sqlite'
    cases = {}
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4)
        record_stage2_run(db_path, name, result)
        cases[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'tk_exception': result['tk_exception'],
            'meta_neural_projection': result['meta_neural_system']['meta_neural_projection'],
            'capacity_satisfied': result['meta_neural_system']['capacity_satisfied'],
            'capacity_margin': result['meta_neural_system']['capacity_margin'],
            'mirror_pool_load_ratio': result['meta_neural_system']['mirror_pool_load_ratio'],
            'pulse_inductance_match_score': result['meta_neural_system']['pulse_inductance_match_score'],
            'parallel_resolution_summary': result['parallel_resolution_summary'],
        }
    payload = {
        'version': 'v203',
        'db_path': str(db_path),
        'cases': cases,
    }
    out = OUTDIR / 'stage2_meta_neural_parallel_execution_summary_v203.json'
    out.write_text(json.dumps(payload, indent=2), encoding='utf-8')
    print(json.dumps(payload, indent=2))


if __name__ == '__main__':
    main()
