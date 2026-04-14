from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_v173_support_source_decomposition_outputs():
    subprocess.run(
        [sys.executable, 'scripts/run_stage1_support_source_decomposition_v173.py'],
        cwd=ROOT,
        check=True,
        env={**os.environ, 'PYTHONPATH': 'src'},
    )
    summary = json.loads((ROOT / 'outputs' / 'stage1_support_source_decomposition_v173' / 'stage1_support_source_decomposition_summary_v173.json').read_text())
    assert summary['cases_total'] == 4
    assert len(summary['interventions']) == 3
    assert summary['dominant_single_source'] == 'pure_vestibular_rotation_tangential_gain_cut'
