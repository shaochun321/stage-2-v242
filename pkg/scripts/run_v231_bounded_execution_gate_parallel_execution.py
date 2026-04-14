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
            'bounded_execution_gate': result['bounded_execution_gate'],
            'family_remediation': result['family_remediation'],
            'trajectory_backfill_binding': result['trajectory_backfill_binding'],
            'information_chain_backfill': result['information_chain_backfill'],
        }
    payload = {'version': 'v231', 'cases': cases}
    out = Path('outputs')
    out.mkdir(exist_ok=True)
    (out / 'v231_bounded_execution_gate_summary.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    db = sqlite3.connect(out / 'v231_bounded_execution_gate_store.sqlite')
    try:
        db.execute(
            'CREATE TABLE IF NOT EXISTS bounded_execution_gate_runs (case_name TEXT PRIMARY KEY, execution_gate_required INTEGER, gate_state TEXT, can_start_bounded_execution INTEGER, execution_contract_axis_coverage REAL, payload_json TEXT)'
        )
        for case_name, item in cases.items():
            gate = item['bounded_execution_gate']
            db.execute(
                'INSERT OR REPLACE INTO bounded_execution_gate_runs(case_name, execution_gate_required, gate_state, can_start_bounded_execution, execution_contract_axis_coverage, payload_json) VALUES (?, ?, ?, ?, ?, ?)',
                (
                    case_name,
                    1 if gate['execution_gate_required'] else 0,
                    str(gate['gate_state']),
                    1 if gate['can_start_bounded_execution'] else 0,
                    float(gate['execution_contract_axis_coverage']),
                    json.dumps(item, ensure_ascii=False),
                ),
            )
        db.commit()
    finally:
        db.close()
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
