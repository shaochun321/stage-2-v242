from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts' / 'run_stage1_negative_branch_readout_anatomy_v188.py'
REPORT = ROOT / 'outputs' / 'stage1_negative_branch_readout_anatomy_report_v188.json'
SUMMARY = ROOT / 'outputs' / 'stage1_negative_branch_readout_anatomy_summary_v188.json'


def test_negative_branch_readout_anatomy_v188() -> None:
    subprocess.run([sys.executable, str(SCRIPT)], check=True)
    assert REPORT.exists()
    assert SUMMARY.exists()
    report = json.loads(REPORT.read_text())
    summary = report['summary']
    assert summary['target_case'] == 'rotation_z_neg'
    assert summary['dominant_readout_subcomponent_overall'] == 'classification_margin'
    assert summary['failure_layer_flip_persists'] is True
    assert len(report['seed_rows']) == 2
