from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from cell_sphere_core.stage2.event_driven_replay_ledger import build_event_driven_replay_ledger_suite
from cell_sphere_core.stage2.governed_case_record_archive import build_governed_case_record_archive_suite
from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.mainline_completion_robustness_validation import build_mainline_completion_robustness_validation_suite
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
            'mainline_completion_robustness_validation': result['mainline_completion_robustness_validation'],
            'event_driven_replay_ledger': result['event_driven_replay_ledger'],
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
    ledger_suite = build_event_driven_replay_ledger_suite(
        {name: item['event_driven_replay_ledger'] for name, item in cases.items()},
        record_suite,
    )
    validation_suite = build_mainline_completion_robustness_validation_suite(
        {name: item['mainline_completion_robustness_validation'] for name, item in cases.items()},
        ledger_suite,
    )
    payload = {
        'version': 'v240',
        'validation_suite': validation_suite,
        'ledger_suite': ledger_suite,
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
    (out / 'v240_mainline_completion_robustness_validation_summary.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    db = sqlite3.connect(out / 'v240_mainline_completion_robustness_validation_store.sqlite')
    try:
        db.execute(
            'CREATE TABLE IF NOT EXISTS mainline_completion_robustness_validation_runs (case_name TEXT PRIMARY KEY, validation_state TEXT, mainline_completion_score REAL, robustness_validation_coverage REAL, modification_patch_coverage REAL, mainline_reopen_required INTEGER, payload_json TEXT)'
        )
        for case_name, item in cases.items():
            rec = item['mainline_completion_robustness_validation']
            db.execute(
                'INSERT OR REPLACE INTO mainline_completion_robustness_validation_runs(case_name, validation_state, mainline_completion_score, robustness_validation_coverage, modification_patch_coverage, mainline_reopen_required, payload_json) VALUES (?, ?, ?, ?, ?, ?, ?)',
                (
                    case_name,
                    str(rec['validation_state']),
                    float(rec['mainline_completion_score']),
                    float(rec['robustness_validation_coverage']),
                    float(rec['modification_patch_coverage']),
                    1 if bool(rec['mainline_reopen_required']) else 0,
                    json.dumps(rec, ensure_ascii=False),
                ),
            )
        db.commit()
    finally:
        db.close()


if __name__ == '__main__':
    main()
