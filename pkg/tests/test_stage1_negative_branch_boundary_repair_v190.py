from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'outputs' / 'stage1_negative_branch_boundary_repair_v190' / 'stage1_negative_branch_boundary_repair_report_v190.json'


def test_negative_branch_boundary_repair_curve() -> None:
    subprocess.run([sys.executable, str(ROOT / 'scripts' / 'run_stage1_negative_branch_boundary_repair_v190.py')], check=True)
    data = json.loads(REPORT.read_text())
    summary = data['summary']
    assert summary['seedwise_original_labels']['7'] == 'translation'
    assert summary['seedwise_minimal_rescue_boost']['7'] == 0.01
    assert summary['readout_side_repair_succeeds_without_shell_change'] is True
