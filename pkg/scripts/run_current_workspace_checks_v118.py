from __future__ import annotations
import subprocess, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent

def run(cmd):
    print('>', ' '.join(cmd))
    subprocess.run(cmd, cwd=BASE, check=True)


def main() -> None:
    py = sys.executable
    run([py, 'analyze_v116_baseline_quarter_step_local_basin_probing_audit.py'])
    run([py, 'analyze_v117_baseline_local_basin_breakpoint_localization_audit.py'])
    run([py, 'analyze_v118_baseline_breakpoint_stability_under_subgrid_perturbation_audit.py'])
    run([py, 'validate_v116_outputs.py'])
    run([py, 'validate_v117_outputs.py'])
    run([py, 'validate_v118_outputs.py'])
    run([py, '-m', 'pytest', '-q', 'tests'])
    print('current workspace checks: OK')

if __name__ == '__main__':
    main()
