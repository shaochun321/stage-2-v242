from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_v172_intervention_decomposition_outputs():
    subprocess.run(
        [sys.executable, 'scripts/run_stage1_intervention_decomposition_v172.py'],
        cwd=ROOT,
        check=True,
        env={**os.environ, 'PYTHONPATH': 'src'},
    )
    summary = json.loads((ROOT / 'outputs' / 'stage1_intervention_decomposition_v172' / 'stage1_intervention_decomposition_summary_v172.json').read_text())
    assert summary['cases_total'] == 5
    assert len(summary['interventions']) == 3
    assert summary['best_shell_reader_cut'] == 'pure_tangential_support_cut'
