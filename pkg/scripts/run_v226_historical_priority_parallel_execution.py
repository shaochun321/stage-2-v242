from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.historical_priority_focus import build_historical_priority_focus
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def main() -> None:
    sim = Stage2BranchSimulator()
    stimuli = sample_stimuli()
    focus_cases = {}
    for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']:
        result = sim.run(stimuli[name], steps=4, stimulus_name=name)
        historical = build_historical_backtest(sim)
        priority = build_historical_priority_focus(
            historical,
            result['information_chain_alignment'],
            result['trajectory_release_binding'],
            result['trajectory_subject_formalization'],
        )
        focus_cases[name] = {
            'eligible_release_ceiling': result['trajectory_release_binding'].get('eligible_release_ceiling', 'hold'),
            'priority': priority,
            'trajectory_subject_formalization': result['trajectory_subject_formalization'],
        }

    payload = {
        'version': 'v226',
        'historical_priority_cases': focus_cases,
    }
    out = Path('outputs')
    out.mkdir(exist_ok=True)
    (out / 'v226_historical_priority_summary.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')

    db = sqlite3.connect(out / 'v226_historical_priority_store.sqlite')
    try:
        db.execute('CREATE TABLE IF NOT EXISTS historical_priority_runs (case_name TEXT PRIMARY KEY, eligible_release_ceiling TEXT, prioritize_historical INTEGER, subject_record_mode TEXT, payload_json TEXT)')
        for case_name, item in focus_cases.items():
            priority = item['priority']
            db.execute(
                'INSERT OR REPLACE INTO historical_priority_runs(case_name, eligible_release_ceiling, prioritize_historical, subject_record_mode, payload_json) VALUES (?, ?, ?, ?, ?)',
                (
                    case_name,
                    item['eligible_release_ceiling'],
                    1 if priority['status']['prioritize_historical_problems'] else 0,
                    priority['status']['subject_record_mode'],
                    json.dumps(item, ensure_ascii=False),
                ),
            )
        db.commit()
    finally:
        db.close()

    print(json.dumps({'version': 'v226', 'cases': focus_cases}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
