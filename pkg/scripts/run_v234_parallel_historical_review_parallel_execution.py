from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.parallel_historical_review import build_parallel_historical_review_suite
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def main() -> None:
    sim = Stage2BranchSimulator()
    cases = {}
    for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']:
        result = sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        cases[name] = {
            'parallel_historical_review': result['parallel_historical_review'],
            'parallel_coupled_launch': result['parallel_coupled_launch'],
            'followup_packet_derivation': result['followup_packet_derivation'],
            'bounded_execution_gate': result['bounded_execution_gate'],
            'family_remediation': result['family_remediation'],
            'historical_family_binding': result['historical_family_binding'],
        }
    historical_backtest = build_historical_backtest(sim)
    suite_summary = build_parallel_historical_review_suite(
        {name: item['parallel_historical_review'] for name, item in cases.items()},
        historical_backtest,
    )
    payload = {
        'version': 'v234',
        'suite_summary': suite_summary,
        'historical_backtest': historical_backtest,
        'cases': cases,
    }
    out = Path('outputs')
    out.mkdir(exist_ok=True)
    (out / 'v234_parallel_historical_review_summary.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    db = sqlite3.connect(out / 'v234_parallel_historical_review_store.sqlite')
    try:
        db.execute(
            'CREATE TABLE IF NOT EXISTS parallel_historical_review_runs (case_name TEXT PRIMARY KEY, review_state TEXT, initial_backtest_complete INTEGER, active_major_issue_count INTEGER, major_issue_initial_review_coverage REAL, payload_json TEXT)'
        )
        for case_name, item in cases.items():
            phr = item['parallel_historical_review']
            db.execute(
                'INSERT OR REPLACE INTO parallel_historical_review_runs(case_name, review_state, initial_backtest_complete, active_major_issue_count, major_issue_initial_review_coverage, payload_json) VALUES (?, ?, ?, ?, ?, ?)',
                (
                    case_name,
                    str(phr['review_state']),
                    1 if phr['initial_backtest_complete'] else 0,
                    int(phr['active_major_issue_count']),
                    float(phr['major_issue_initial_review_coverage']),
                    json.dumps(item, ensure_ascii=False),
                ),
            )
        db.commit()
    finally:
        db.close()
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
