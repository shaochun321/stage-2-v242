from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def run(cmd: list[str], env=None):
    print('$', ' '.join(cmd))
    subprocess.run(cmd, cwd=ROOT, check=True, env=env)


def main():
    env = dict(__import__('os').environ)
    env['PYTHONPATH'] = 'src'
    run([sys.executable, 'analyze_v120_frozen_ledger_branch_rationale_and_operation_modes.py'], env=env)
    run([sys.executable, 'validate_v120_outputs.py'], env=env)
    run([sys.executable, '-m', 'pytest', '-q', 'tests/test_v120_frozen_ledger_branch_rationale_and_operation_modes.py'], env=env)
    print('build_v120_all: OK')

if __name__ == '__main__':
    main()
