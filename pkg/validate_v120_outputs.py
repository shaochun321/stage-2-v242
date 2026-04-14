from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
required = [
    'START_HERE_STAGE1_v120.md',
    'PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v120.md',
    'FROZEN_LEDGER_BRANCH_RATIONALE_AND_OPERATION_MODES_STAGE1_v120.md',
    'EXECUTION_MODES_AND_REPRO_MATRIX_STAGE1_v120.md',
    'STAGE1_FROZEN_LEDGER_BRANCH_RATIONALE_AND_OPERATION_MODES_V120_REPORT.md',
    'stage1_frozen_ledger_branch_rationale_and_operation_modes_v120_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v120.md',
    'WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v120.md',
    'MANIFEST_v120.json',
    'run_current_workspace_checks_v120.py',
]
missing = [f for f in required if not (ROOT / f).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))
analysis = json.loads((ROOT / 'stage1_frozen_ledger_branch_rationale_and_operation_modes_v120_analysis.json').read_text())
assert analysis['full_core_present'] is True
assert analysis['core_import_ok'] is True
assert analysis['governance_position']['frozen_ledger_branch_replaces_core'] is False
assert analysis['tests_collected_total'] >= 250
print('validate_v120_outputs: OK')
