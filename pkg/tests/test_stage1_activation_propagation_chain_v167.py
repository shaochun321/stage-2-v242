from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


def test_activation_propagation_chain_report_builds() -> None:
    root = Path(__file__).resolve().parents[1]
    script = root / 'scripts' / 'run_stage1_activation_propagation_chain_v167.py'
    subprocess.run([sys.executable, str(script)], check=True)
    summary = json.loads((root / 'outputs' / 'stage1_activation_propagation_chain_v167' / 'stage1_activation_propagation_chain_summary_v167.json').read_text())
    assert summary['cases_total'] == 5
    assert summary['reader_reorganization_boundary'] == 'external_readout'
    assert summary['dominant_body_native_flow'] == 'motion_flow -> structural_coherence'
    assert summary['dominant_reader_flow'] == 'shell_virtualization -> protocol_transport'
