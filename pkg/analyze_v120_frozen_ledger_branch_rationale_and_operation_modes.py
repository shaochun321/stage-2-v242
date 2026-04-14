from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def collect_tests_count() -> int:
    cmd = [sys.executable, '-m', 'pytest', '--collect-only', '-q', 'tests']
    out = subprocess.check_output(cmd, cwd=ROOT, env={**dict(), **__import__('os').environ, 'PYTHONPATH': 'src'}, text=True)
    for line in out.splitlines()[::-1]:
        if 'tests collected' in line:
            return int(line.split()[0])
    raise RuntimeError('Could not parse collected test count')


def main() -> None:
    import importlib
    sys.path.insert(0, str(ROOT / 'src'))
    core = importlib.import_module('cell_sphere_core')
    bundles = importlib.import_module('cell_sphere_core.analysis.interface_bundles')

    analysis = {
        'release_version': 'v120',
        'release_type': 'full-core + frozen-ledger branch rationale and operation modes',
        'full_core_present': (ROOT / 'src' / 'cell_sphere_core').exists(),
        'interface_bundles_present': hasattr(bundles, 'CHANNEL_NAMES'),
        'core_import_ok': core is not None,
        'channel_name_count': len(bundles.CHANNEL_NAMES),
        'tests_collected_total': collect_tests_count(),
        'branch_chain_versions_present': ['v116', 'v117', 'v118', 'v119'],
        'execution_modes': {
            'full_core_mode': {
                'entry_command': 'PYTHONPATH=src pytest -q tests',
                'purpose': 'exercise the original repository body and historical/core tests',
            },
            'frozen_ledger_branch_mode': {
                'entry_command': 'python run_current_workspace_checks_v120.py',
                'purpose': 'reproduce current branch-local audits under fixed ledgers',
            },
        },
        'governance_position': {
            'frozen_ledger_branch_allowed': True,
            'frozen_ledger_branch_replaces_core': False,
            'reason': 'use fixed ledgers to isolate chart/reader evolution without substrate drift',
        },
        'authoritative_reading': 'v120 formalizes two execution modes inside one migration-ready full-core workspace: the full-core body remains authoritative, while frozen-ledger branch work is explicitly allowed only as a derived observed-slice audit mode.'
    }
    out = ROOT / 'stage1_frozen_ledger_branch_rationale_and_operation_modes_v120_analysis.json'
    out.write_text(json.dumps(analysis, indent=2, ensure_ascii=False), encoding='utf-8')
    print(out.name)


if __name__ == '__main__':
    main()
