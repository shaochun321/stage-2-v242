from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'outputs' / 'stage1_semi_intervention_tracing_v170' / 'stage1_semi_intervention_tracing_summary_v170.json'


def _run():
    subprocess.run(
        [sys.executable, 'scripts/run_stage1_semi_intervention_tracing_v170.py'],
        cwd=ROOT,
        env={**os.environ, 'PYTHONPATH': 'src'},
        check=True,
    )


def test_v170_report_exists_and_targets_mode_contrast():
    _run()
    summary = json.loads(REPORT.read_text())
    assert summary['dynamic_cases_intervened'] == 4
    strongest = summary['strongest_sensor_to_mode_contrast_links'][0]
    assert strongest['sensor_primitive'] == 'tangential_motion'
    top_effect = summary['average_intervention_effects'][0]
    assert top_effect['target_sensor_primitive'] == 'tangential_motion'
    assert top_effect['avg_delta_process_mode_contrast'] > 0
