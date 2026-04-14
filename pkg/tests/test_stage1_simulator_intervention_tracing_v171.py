from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'outputs' / 'stage1_simulator_intervention_tracing_v171' / 'stage1_simulator_intervention_tracing_summary_v171.json'


def _run():
    subprocess.run(
        [sys.executable, 'scripts/run_stage1_simulator_intervention_tracing_v171.py'],
        cwd=ROOT,
        env={**os.environ, 'PYTHONPATH': 'src'},
        check=True,
    )


def test_v171_simulator_intervention_reduces_tangential_and_downstream_transport():
    _run()
    summary = json.loads(REPORT.read_text())
    avg = summary['average_dynamic_delta']
    assert summary['dynamic_cases'] == 4
    assert avg['sensor_tangential_motion_reduction'] > 0
    assert avg['readout_shell_virtualization_drop'] > 0
    assert avg['interface_protocol_transport_drop'] > 0
