from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(cmd: list[str]) -> None:
    print('$', ' '.join(cmd))
    subprocess.run(cmd, cwd=ROOT, check=True)


def main() -> None:
    # core smoke import
    run([sys.executable, '-c', 'import sys; sys.path.insert(0, "src"); import cell_sphere_core; from cell_sphere_core.analysis import interface_bundles; print("core smoke: OK", len(interface_bundles.CHANNEL_NAMES))'])
    # analyses
    run([sys.executable, 'analyze_v116_baseline_quarter_step_local_basin_probing_audit.py'])
    run([sys.executable, 'analyze_v117_baseline_local_basin_breakpoint_localization_audit.py'])
    run([sys.executable, 'analyze_v118_baseline_breakpoint_stability_under_subgrid_perturbation_audit.py'])
    run([sys.executable, 'analyze_v119_full_core_reanchor.py'])
    # validators
    run([sys.executable, 'validate_v116_outputs.py'])
    run([sys.executable, 'validate_v117_outputs.py'])
    run([sys.executable, 'validate_v118_outputs.py'])
    run([sys.executable, 'validate_v119_outputs.py'])
    # selected current tests
    run([sys.executable, '-m', 'pytest', '-q', 'tests/test_v116_baseline_quarter_step_local_basin_probing_audit.py', 'tests/test_v117_baseline_local_basin_breakpoint_localization_audit.py', 'tests/test_v118_baseline_breakpoint_stability_under_subgrid_perturbation_audit.py', 'tests/test_v119_full_core_reanchor.py'])
    print('current workspace checks: OK')


if __name__ == '__main__':
    main()
