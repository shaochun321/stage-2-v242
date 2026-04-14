from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run


def main() -> None:
    simulator = Stage2BranchSimulator()
    results = {}
    db_path = Path('outputs') / 'v202_tk_exception_store.sqlite'
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4)
        results[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'tk_exception': result['tk_exception'],
            'parallel_resolution_summary': result['parallel_resolution_summary'],
            'substrate_transition_modes': [row['dominant_mode'] for row in result['substrate_transition_trace']],
        }
        record_stage2_run(db_path, name, result)
    payload = {
        'version': 'v202',
        'db_path': str(db_path),
        'results': results,
    }
    out = Path('outputs') / 'v202_parallel_execution_summary.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2), encoding='utf-8')
    print(json.dumps(payload, indent=2))


if __name__ == '__main__':
    main()
