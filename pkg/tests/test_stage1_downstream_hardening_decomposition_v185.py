from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUMMARY = ROOT / 'outputs' / 'stage1_downstream_hardening_decomposition_v185' / 'stage1_downstream_hardening_decomposition_summary_v185.json'


def test_v185_downstream_hardening_decomposition_runs() -> None:
    subprocess.run([sys.executable, 'scripts/run_stage1_downstream_hardening_decomposition_v185.py'], cwd=ROOT, check=True)
    data = json.loads(SUMMARY.read_text())
    assert data['target_intervention'] == 'vestibular_rotation_tangential_gain_cut'
    assert data['dominant_fragility_case_mean'] in {'rotation_z_pos', 'rotation_z_neg'}
    assert len(data['by_case_mean']) == 2
