
from __future__ import annotations
import subprocess, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent

def run(*args: str) -> None:
    subprocess.run([sys.executable, *args], cwd=BASE, check=True)

if __name__ == '__main__':
    run('analyze_v122_historical_output_backfill_map_and_optional_extended_test_tier_audit.py')
    run('validate_v122_outputs.py')
    subprocess.run([sys.executable, '-m', 'pytest', '-q', 'tests/test_v122_historical_output_backfill_map_and_optional_extended_test_tier_audit.py'], cwd=BASE, check=True)
    print('build_v122_all: OK')
