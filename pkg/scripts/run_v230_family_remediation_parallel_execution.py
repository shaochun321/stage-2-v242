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
            'family_remediation': result['family_remediation'],
            'historical_family_binding': result['historical_family_binding'],
            'trajectory_backfill_binding': result['trajectory_backfill_binding'],
            'trajectory_release_binding': result['trajectory_release_binding'],
        }
    payload = {'version': 'v230', 'cases': cases}
    out = Path('outputs')
    out.mkdir(exist_ok=True)
    (out / 'v230_family_remediation_summary.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    db = sqlite3.connect(out / 'v230_family_remediation_store.sqlite')
    try:
        db.execute(
            'CREATE TABLE IF NOT EXISTS family_remediation_runs (case_name TEXT PRIMARY KEY, family_remediation_required INTEGER, family_task_coverage REAL, execution_readiness TEXT, payload_json TEXT)'
        )
        for case_name, item in cases.items():
            remediation = item['family_remediation']
            db.execute(
                'INSERT OR REPLACE INTO family_remediation_runs(case_name, family_remediation_required, family_task_coverage, execution_readiness, payload_json) VALUES (?, ?, ?, ?, ?)',
                (
                    case_name,
                    1 if remediation['family_remediation_required'] else 0,
                    float(remediation['family_task_coverage']),
                    str(remediation['execution_readiness']),
                    json.dumps(item, ensure_ascii=False),
                ),
            )
        db.commit()
    finally:
        db.close()
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
