from __future__ import annotations
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if not (ROOT / 'tests').exists() and Path('/mnt/data/tests').exists():
    ROOT = Path('/mnt/data')

env = {**os.environ, 'PYTHONPATH': 'src'}
for cmd in [
    [sys.executable, 'analyze_v121_full_core_representative_execution_and_test_stratification_audit.py'],
    [sys.executable, 'validate_v121_outputs.py'],
    ['pytest', '-q', 'tests/test_v121_full_core_representative_execution_and_test_stratification_audit.py'],
]:
    proc = subprocess.run(cmd, cwd=ROOT, env=env)
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)
print('build_v121_all: OK')
