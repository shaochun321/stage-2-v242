from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.parallel_historical_review import build_parallel_historical_review_suite
from cell_sphere_core.stage2.parallel_issue_routing import build_parallel_issue_routing_suite
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def main() -> None:
    sim = Stage2BranchSimulator()
    cases = {}
    for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']:
        result = sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        cases[name] = {
            'parallel_issue_routing': result['parallel_issue_routing'],
            'parallel_historical_review': result['parallel_historical_review'],
            'parallel_coupled_launch': result['parallel_coupled_launch'],
            'followup_packet_derivation': result['followup_packet_derivation'],
            'bounded_execution_gate': result['bounded_execution_gate'],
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
    payload = {
        'version': 'v235',
        'route_suite': route_suite,
        'review_suite': review_suite,
        'historical_backtest': historical_backtest,
        'cases': cases,
    }
    out = Path('outputs')
    out.mkdir(exist_ok=True)
    (out / 'v235_parallel_issue_routing_summary.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    db = sqlite3.connect(out / 'v235_parallel_issue_routing_store.sqlite')
    try:
        db.execute(
            'CREATE TABLE IF NOT EXISTS parallel_issue_routing_runs (case_name TEXT PRIMARY KEY, route_state TEXT, parallel_issue_route_coverage REAL, active_parallel_problem_count INTEGER, main_parallel_packet_count INTEGER, shadow_packet_count INTEGER, payload_json TEXT)'
        )
        for case_name, item in cases.items():
            route = item['parallel_issue_routing']
            db.execute(
                'INSERT OR REPLACE INTO parallel_issue_routing_runs(case_name, route_state, parallel_issue_route_coverage, active_parallel_problem_count, main_parallel_packet_count, shadow_packet_count, payload_json) VALUES (?, ?, ?, ?, ?, ?, ?)',
                (
                    case_name,
                    str(route['route_state']),
                    float(route['parallel_issue_route_coverage']),
                    int(route['active_parallel_problem_count']),
                    int(route['main_parallel_packet_count']),
                    int(route['shadow_packet_count']),
                    json.dumps(route, ensure_ascii=False),
                ),
            )
        db.commit()
    finally:
        db.close()


if __name__ == '__main__':
    main()
