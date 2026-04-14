from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.parallel_execution_wave_plan import build_parallel_execution_wave_suite
from cell_sphere_core.stage2.parallel_historical_review import build_parallel_historical_review_suite
from cell_sphere_core.stage2.parallel_issue_routing import build_parallel_issue_routing_suite
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def main() -> None:
    sim = Stage2BranchSimulator()
    cases = {}
    for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']:
        result = sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        cases[name] = {
            'parallel_execution_wave_plan': result['parallel_execution_wave_plan'],
            'parallel_issue_routing': result['parallel_issue_routing'],
            'parallel_historical_review': result['parallel_historical_review'],
            'parallel_coupled_launch': result['parallel_coupled_launch'],
        }
    historical_backtest = build_historical_backtest(sim)
    review_suite = build_parallel_historical_review_suite(
        {name: item['parallel_historical_review'] for name, item in cases.items()},
        historical_backtest,
    )
    route_suite = build_parallel_issue_routing_suite(
        {name: item['parallel_issue_routing'] for name, item in cases.items()},
        review_suite,
    )
    wave_suite = build_parallel_execution_wave_suite(
        {name: item['parallel_execution_wave_plan'] for name, item in cases.items()},
        route_suite,
    )
    payload = {
        'version': 'v236',
        'wave_suite': wave_suite,
        'route_suite': route_suite,
        'review_suite': review_suite,
        'historical_backtest': historical_backtest,
        'cases': cases,
    }
    out = Path('outputs')
    out.mkdir(exist_ok=True)
    (out / 'v236_parallel_execution_wave_plan_summary.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    db = sqlite3.connect(out / 'v236_parallel_execution_wave_plan_store.sqlite')
    try:
        db.execute(
            'CREATE TABLE IF NOT EXISTS parallel_execution_wave_plan_runs (case_name TEXT PRIMARY KEY, wave_state TEXT, parallel_wave_plan_coverage REAL, main_wave_count INTEGER, shadow_wave_count INTEGER, archive_watch_count INTEGER, payload_json TEXT)'
        )
        for case_name, item in cases.items():
            plan = item['parallel_execution_wave_plan']
            db.execute(
                'INSERT OR REPLACE INTO parallel_execution_wave_plan_runs(case_name, wave_state, parallel_wave_plan_coverage, main_wave_count, shadow_wave_count, archive_watch_count, payload_json) VALUES (?, ?, ?, ?, ?, ?, ?)',
                (
                    case_name,
                    str(plan['wave_state']),
                    float(plan['parallel_wave_plan_coverage']),
                    int(plan['main_wave_count']),
                    int(plan['shadow_wave_count']),
                    int(plan['archive_watch_count']),
                    json.dumps(plan, ensure_ascii=False),
                ),
            )
        db.commit()
    finally:
        db.close()


if __name__ == '__main__':
    main()
