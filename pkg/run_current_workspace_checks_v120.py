from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(cmd: list[str], extra_env: dict[str, str] | None = None) -> None:
    env = dict(__import__('os').environ)
    if extra_env:
        env.update(extra_env)
    print('$', ' '.join(cmd))
    subprocess.run(cmd, cwd=ROOT, check=True, env=env)


def main() -> None:
    run([sys.executable, '-c', 'import sys; sys.path.insert(0, "src"); import cell_sphere_core; from cell_sphere_core.analysis import interface_bundles; print("core smoke: OK", len(interface_bundles.CHANNEL_NAMES))'])
    for script in [
        'analyze_v116_baseline_quarter_step_local_basin_probing_audit.py',
        'analyze_v117_baseline_local_basin_breakpoint_localization_audit.py',
        'analyze_v118_baseline_breakpoint_stability_under_subgrid_perturbation_audit.py',
        'analyze_v119_full_core_reanchor.py',
        'analyze_v120_frozen_ledger_branch_rationale_and_operation_modes.py',
    ]:
        run([sys.executable, script])
    for script in [
        'validate_v116_outputs.py',
        'validate_v117_outputs.py',
        'validate_v118_outputs.py',
        'validate_v119_outputs.py',
        'validate_v120_outputs.py',
    ]:
        run([sys.executable, script])
    run([sys.executable, '-m', 'pytest', '-q',
         'tests/test_v116_baseline_quarter_step_local_basin_probing_audit.py',
         'tests/test_v117_baseline_local_basin_breakpoint_localization_audit.py',
         'tests/test_v118_baseline_breakpoint_stability_under_subgrid_perturbation_audit.py',
         'tests/test_v119_full_core_reanchor.py',
         'tests/test_v120_frozen_ledger_branch_rationale_and_operation_modes.py'],
        {'PYTHONPATH': 'src'})
    print('current workspace checks: OK')


if __name__ == '__main__':
    main()
