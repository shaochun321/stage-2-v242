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
            'historical_family_binding': result['historical_family_binding'],
            'semantic_family_binding': result['semantic_family_binding'],
            'trajectory_backfill_binding': result['trajectory_backfill_binding'],
            'degradation_mainline_promotion': result['degradation_mainline_promotion'],
        }
    payload = {'version': 'v229', 'cases': cases}
    out = Path('outputs')
    out.mkdir(exist_ok=True)
    (out / 'v229_historical_family_binding_summary.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    db = sqlite3.connect(out / 'v229_historical_family_binding_store.sqlite')
    try:
        db.execute('CREATE TABLE IF NOT EXISTS historical_family_binding_runs (case_name TEXT PRIMARY KEY, historical_family_focus_required INTEGER, binding_score REAL, payload_json TEXT)')
        for case_name, item in cases.items():
            binding = item['historical_family_binding']
            db.execute(
                'INSERT OR REPLACE INTO historical_family_binding_runs(case_name, historical_family_focus_required, binding_score, payload_json) VALUES (?, ?, ?, ?)',
                (case_name, 1 if binding['historical_family_focus_required'] else 0, float(binding['binding_score']), json.dumps(item, ensure_ascii=False)),
            )
        db.commit()
    finally:
        db.close()
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
