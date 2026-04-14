from __future__ import annotations
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUMMARY = ROOT / 'outputs' / 'stage1_positive_negative_branch_split_v186' / 'stage1_positive_negative_branch_split_summary_v186.json'


def test_v186_positive_negative_branch_split_runs() -> None:
    subprocess.run([sys.executable, 'scripts/run_stage1_positive_negative_branch_split_v186.py'], cwd=ROOT, check=True)
    data = json.loads(SUMMARY.read_text())
    assert data['highest_combined_fragility_branch'] == 'rotation_z_pos'
    assert data['readout_first_fragility_branch'] == 'rotation_z_neg'
    assert data['interface_first_fragility_branch'] == 'rotation_z_pos'
