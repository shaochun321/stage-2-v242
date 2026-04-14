from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
REQUIRED = [
    'START_HERE_STAGE1_v119.md',
    'PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v119.md',
    'PROJECT_HANDOFF_STAGE1_v119.md',
    'WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v119.md',
    'HISTORY_OPERATIONS_AND_BRANCH_NAVIGATION_STAGE1_v119.md',
    'STAGE1_FULL_CORE_REANCHOR_V119_REPORT.md',
    'stage1_full_core_reanchor_v119_analysis.json',
    'run_current_workspace_checks_v119.py',
    'src/cell_sphere_core/__init__.py',
    'src/cell_sphere_core/analysis/interface_bundles.py',
    'src/cell_sphere_core/tissue/foam_network.py',
    'tests/test_v119_full_core_reanchor.py',
]


def main() -> None:
    missing = [p for p in REQUIRED if not (BASE / p).exists()]
    if missing:
        raise SystemExit('Missing: ' + ', '.join(missing))
    if (BASE / 'ws').exists():
        raise SystemExit('Unexpected legacy ws wrapper present at root')
    data = json.loads((BASE / 'stage1_full_core_reanchor_v119_analysis.json').read_text(encoding='utf-8'))
    assert all(data['core_presence'].values())
    assert all(data['branch_chain_presence'].values())
    print('validate_v119_outputs: OK')


if __name__ == '__main__':
    main()
