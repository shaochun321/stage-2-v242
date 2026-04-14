from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from cell_sphere_core.stage2.governed_case_record_archive import build_governed_case_record_archive_suite
from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.parallel_execution_wave_plan import build_parallel_execution_wave_suite
from cell_sphere_core.stage2.parallel_execution_writeback_acceptance import build_parallel_execution_writeback_acceptance_suite
from cell_sphere_core.stage2.parallel_historical_review import build_parallel_historical_review_suite
from cell_sphere_core.stage2.parallel_issue_routing import build_parallel_issue_routing_suite
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


def main() -> None:
    sim = Stage2BranchSimulator()
    cases = {}
    for name in ['baseline', 'translation_x_pos', 'translation_x_neg_shell0_placeholder']:
        result = sim.run(sample_stimuli()[name], steps=4, stimulus_name=name)
        cases[name] = {
            'governed_case_record_archive': result['governed_case_record_archive'],
            'parallel_execution_writeback_acceptance': result['parallel_execution_writeback_acceptance'],
            'parallel_execution_wave_plan': result['parallel_execution_wave_plan'],
            'parallel_issue_routing': result['parallel_issue_routing'],
            'parallel_historical_review': result['parallel_historical_review'],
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
    acceptance_suite = build_parallel_execution_writeback_acceptance_suite(
        {name: item['parallel_execution_writeback_acceptance'] for name, item in cases.items()},
        wave_suite,
    )
    record_suite = build_governed_case_record_archive_suite(
        {name: item['governed_case_record_archive'] for name, item in cases.items()},
        acceptance_suite,
    )
    payload = {
        'version': 'v238',
        'record_suite': record_suite,
        'acceptance_suite': acceptance_suite,
        'wave_suite': wave_suite,
        'route_suite': route_suite,
        'review_suite': review_suite,
        'historical_backtest': historical_backtest,
        'cases': cases,
    }
    out = Path('outputs')
    out.mkdir(exist_ok=True)
    (out / 'v238_governed_case_record_archive_summary.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    db = sqlite3.connect(out / 'v238_governed_case_record_archive_store.sqlite')
    try:
        db.execute(
            'CREATE TABLE IF NOT EXISTS governed_case_record_archive_runs (case_name TEXT PRIMARY KEY, record_state TEXT, governed_record_coverage REAL, provenance_record_coverage REAL, case_record_publishable INTEGER, packet_acceptance_recorded INTEGER, payload_json TEXT)'
        )
        for case_name, item in cases.items():
            rec = item['governed_case_record_archive']
            db.execute(
                'INSERT OR REPLACE INTO governed_case_record_archive_runs(case_name, record_state, governed_record_coverage, provenance_record_coverage, case_record_publishable, packet_acceptance_recorded, payload_json) VALUES (?, ?, ?, ?, ?, ?, ?)',
                (
                    case_name,
                    str(rec['record_state']),
                    float(rec['governed_record_coverage']),
                    float(rec['provenance_record_coverage']),
                    1 if bool(rec['case_record_publishable']) else 0,
                    1 if bool(rec['packet_acceptance_recorded']) else 0,
                    json.dumps(rec, ensure_ascii=False),
                ),
            )
        db.commit()
    finally:
        db.close()


if __name__ == '__main__':
    main()
