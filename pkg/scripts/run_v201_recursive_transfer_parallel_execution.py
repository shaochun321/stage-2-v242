from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli

ROOT = Path(__file__).resolve().parents[1]
OUTDIR = ROOT / 'outputs' / 'stage2_recursive_transfer_parallel_execution_v201'


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    sim = Stage2BranchSimulator()
    runs = {}
    for name, stimulus in sample_stimuli().items():
        steps = 5 if 'shell0' in name else 4
        runs[name] = sim.run(stimulus, steps=steps)
    summary = {
        'version': 'v201',
        'cases': {
            name: {
                'semantic_label': payload['semantic_projection']['semantic_label'],
                'semantic_confidence': payload['semantic_projection']['semantic_confidence'],
                'substrate_sampling_projection': payload['semantic_projection'].get('substrate_sampling_projection'),
                'queue_head': payload['parallel_resolution_queue'][:5],
                'parallel_resolution_summary': payload['parallel_resolution_summary'],
                'substrate_trace': {
                    'steps': len(payload['substrate_trace']),
                    'first_strata': payload['substrate_trace'][0]['interface_bundle_discrete_strata'],
                },
                'substrate_transition_trace': {
                    'steps': len(payload['substrate_transition_trace']),
                    'first_transition': payload['substrate_transition_trace'][0] if payload['substrate_transition_trace'] else None,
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
    (OUTDIR / 'stage2_recursive_transfer_parallel_execution_v201.json').write_text(json.dumps(runs, indent=2), encoding='utf-8')
    (OUTDIR / 'stage2_recursive_transfer_parallel_execution_summary_v201.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
