from __future__ import annotations
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if not (ROOT / 'tests').exists() and Path('/mnt/data/tests').exists():
    ROOT = Path('/mnt/data')

env = {**os.environ, 'PYTHONPATH': 'src'}
files = [
    'tests/test_build.py',
    'tests/test_tissue.py',
    'tests/test_step17_readout.py',
    'tests/test_step18_interface.py',
    'tests/test_step19_protocol.py',
]
for f in files:
    proc = subprocess.run(['pytest', '-q', f], cwd=ROOT, env=env)
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)
print('representative full-core smoke: OK')
