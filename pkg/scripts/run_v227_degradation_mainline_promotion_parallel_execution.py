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
            'degradation_mainline_promotion': result['degradation_mainline_promotion'],
            'primary_issue_board': result['construction_focus_guard']['primary_issue_board'],
            'trajectory_release_binding': result['trajectory_release_binding'],
        }
    payload = {'version': 'v227', 'cases': cases}
    out = Path('outputs')
    out.mkdir(exist_ok=True)
    (out / 'v227_degradation_mainline_promotion_summary.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    db = sqlite3.connect(out / 'v227_degradation_mainline_promotion_store.sqlite')
    try:
        db.execute('CREATE TABLE IF NOT EXISTS degradation_promotion_runs (case_name TEXT PRIMARY KEY, promoted INTEGER, process_linkage_score REAL, payload_json TEXT)')
        for case_name, item in cases.items():
            promo = item['degradation_mainline_promotion']
            db.execute(
                'INSERT OR REPLACE INTO degradation_promotion_runs(case_name, promoted, process_linkage_score, payload_json) VALUES (?, ?, ?, ?)',
                (case_name, 1 if promo['temporary_mainline_promotion'] else 0, float(promo['process_linkage_score']), json.dumps(item, ensure_ascii=False)),
            )
        db.commit()
    finally:
        db.close()
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
