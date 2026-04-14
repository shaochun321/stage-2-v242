from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli

ROOT = Path(__file__).resolve().parents[1]
OUTDIR = ROOT / 'outputs' / 'stage2_recursive_substrate_parallel_execution_v200'


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    sim = Stage2BranchSimulator()
    runs = {}
    for name, stimulus in sample_stimuli().items():
        steps = 5 if 'shell0' in name else 4
        runs[name] = sim.run(stimulus, steps=steps)
    summary = {
        'version': 'v200',
        'cases': {
            name: {
                'semantic_label': payload['semantic_projection']['semantic_label'],
                'semantic_confidence': payload['semantic_projection']['semantic_confidence'],
                'queue_head': payload['parallel_resolution_queue'][:4],
                'parallel_resolution_summary': payload['parallel_resolution_summary'],
                'substrate_trace': {
                    'steps': len(payload['substrate_trace']),
                    'first_strata': payload['substrate_trace'][0]['interface_bundle_discrete_strata'],
                },
                'recursive_trace': {
                    'node_count': payload['recursive_correspondence_trace']['node_count'],
                    'edge_count': payload['recursive_correspondence_trace']['edge_count'],
                    'is_closed_loop': payload['recursive_correspondence_trace']['is_closed_loop'],
                },
            }
            for name, payload in runs.items()
        },
    }
    (OUTDIR / 'stage2_recursive_substrate_parallel_execution_v200.json').write_text(json.dumps(runs, indent=2), encoding='utf-8')
    (OUTDIR / 'stage2_recursive_substrate_parallel_execution_summary_v200.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
