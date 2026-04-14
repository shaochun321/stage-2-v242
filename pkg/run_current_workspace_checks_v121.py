from __future__ import annotations
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if not (ROOT / 'tests').exists() and Path('/mnt/data/tests').exists():
    ROOT = Path('/mnt/data')

env = {**os.environ, 'PYTHONPATH': 'src'}
commands = [
    [sys.executable, 'analyze_v121_full_core_representative_execution_and_test_stratification_audit.py'],
    [sys.executable, 'validate_v119_outputs.py'],
    [sys.executable, 'validate_v120_outputs.py'],
    [sys.executable, 'validate_v121_outputs.py'],
    [sys.executable, 'run_representative_full_core_smoke_v121.py'],
    ['pytest', '-q', 'tests/test_v119_full_core_reanchor.py', 'tests/test_v120_frozen_ledger_branch_rationale_and_operation_modes.py', 'tests/test_v121_full_core_representative_execution_and_test_stratification_audit.py'],
]
for cmd in commands:
    proc = subprocess.run(cmd, cwd=ROOT, env=env)
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)
print('current workspace checks: OK')
