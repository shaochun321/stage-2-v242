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
            'followup_packet_derivation': result['followup_packet_derivation'],
            'bounded_execution_gate': result['bounded_execution_gate'],
            'family_remediation': result['family_remediation'],
            'trajectory_backfill_binding': result['trajectory_backfill_binding'],
            'information_chain_backfill': result['information_chain_backfill'],
        }
    payload = {'version': 'v232', 'cases': cases}
    out = Path('outputs')
    out.mkdir(exist_ok=True)
    (out / 'v232_followup_packet_derivation_summary.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    db = sqlite3.connect(out / 'v232_followup_packet_derivation_store.sqlite')
    try:
        db.execute(
            'CREATE TABLE IF NOT EXISTS followup_packet_derivation_runs (case_name TEXT PRIMARY KEY, packet_derivation_required INTEGER, packet_board_state TEXT, packetized_axis_coverage REAL, startable_axis_coverage REAL, payload_json TEXT)'
        )
        for case_name, item in cases.items():
            fp = item['followup_packet_derivation']
            db.execute(
                'INSERT OR REPLACE INTO followup_packet_derivation_runs(case_name, packet_derivation_required, packet_board_state, packetized_axis_coverage, startable_axis_coverage, payload_json) VALUES (?, ?, ?, ?, ?, ?)',
                (
                    case_name,
                    1 if fp['packet_derivation_required'] else 0,
                    str(fp['packet_board_state']),
                    float(fp['packetized_axis_coverage']),
                    float(fp['startable_axis_coverage']),
                    json.dumps(item, ensure_ascii=False),
                ),
            )
        db.commit()
    finally:
        db.close()
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
