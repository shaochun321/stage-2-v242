from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def main() -> None:
    sim = Stage2BranchSimulator()
    cases = {}
    for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']:
        result = sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        cases[name] = {
            'parallel_coupled_launch': result['parallel_coupled_launch'],
            'followup_packet_derivation': result['followup_packet_derivation'],
            'bounded_execution_gate': result['bounded_execution_gate'],
            'family_remediation': result['family_remediation'],
            'trajectory_backfill_binding': result['trajectory_backfill_binding'],
            'information_chain_backfill': result['information_chain_backfill'],
        }
    payload = {'version': 'v233', 'cases': cases}
    out = Path('outputs')
    out.mkdir(exist_ok=True)
    (out / 'v233_parallel_coupled_launch_summary.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    db = sqlite3.connect(out / 'v233_parallel_coupled_launch_store.sqlite')
    try:
        db.execute(
            'CREATE TABLE IF NOT EXISTS parallel_coupled_launch_runs (case_name TEXT PRIMARY KEY, parallel_coupling_required INTEGER, coupling_state TEXT, parallel_ready_axis_coverage REAL, governed_axis_coverage REAL, payload_json TEXT)'
        )
        for case_name, item in cases.items():
            pcl = item['parallel_coupled_launch']
            db.execute(
                'INSERT OR REPLACE INTO parallel_coupled_launch_runs(case_name, parallel_coupling_required, coupling_state, parallel_ready_axis_coverage, governed_axis_coverage, payload_json) VALUES (?, ?, ?, ?, ?, ?)',
                (
                    case_name,
                    1 if pcl['parallel_coupling_required'] else 0,
                    str(pcl['coupling_state']),
                    float(pcl['parallel_ready_axis_coverage']),
                    float(pcl['governed_axis_coverage']),
                    json.dumps(item, ensure_ascii=False),
                ),
            )
        db.commit()
    finally:
        db.close()
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
