from __future__ import annotations

import json
from pathlib import Path

BASE = Path('/mnt/data')
REQUIRED = [
    'STAGE1_NARROW_RUNTIME_ADJUSTMENT_BRANCHES_V100_REPORT.md',
    'stage1_narrow_runtime_adjustment_branches_v100_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v100.md',
    'NEXT_CHAT_BOOTSTRAP_v100.txt',
    'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v100.md',
    'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v100.md',
    'BACKUP_AND_REJECTED_PATHS_STAGE1_v100.md',
    'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v100.md',
    'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v100.md',
    'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v100.md',
    'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v100.md',
    'RESIDUAL_CONDITION_ATLAS_STAGE1_v100.md',
    'READER_RUNTIME_ADJUSTMENT_BRANCHES_SPEC_STAGE1_v100.md',
    'READER_RUNTIME_BRANCH_ACCEPTANCE_MATRIX_STAGE1_v100.md',
    'BASELINE_COVER_REPAIR_BRANCH_TRACE_STAGE1_v100.json',
    'ROTATION_SUPPORT_BRIDGE_BRANCH_TRACE_STAGE1_v100.json',
    'MANIFEST_v100.json',
    'OUTPUT_FILE_TABLE_v100_BILINGUAL.md',
    'analyze_v100_narrow_runtime_adjustment_branches.py',
    'build_v100_all.py',
    'reader_runtime_adjustment_branches_v100.py',
    'test_v100_narrow_runtime_adjustment_branches.py',
    'cell_sphere_core_stage1_restart_full_v100.zip',
    'cell_sphere_core_stage1_handoff_bundle_v100.zip',
    'cell_sphere_core_stage1_reports_only_v100.zip',
    'cell_sphere_core_stage1_reanalysis_inputs_v100.zip',
]
missing = [name for name in REQUIRED if not (BASE / name).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))

data = json.loads((BASE / 'stage1_narrow_runtime_adjustment_branches_v100_analysis.json').read_text(encoding='utf-8'))
baseline = data['runtime_adjustment_branches']['baseline_cover_repair_branch']
rotation = data['runtime_adjustment_branches']['rotation_support_bridge_branch']
assert baseline['branch_run']['summary']['phi_cover_ratio'] == 0.25
assert baseline['acceptance']['accepted'] is False
assert rotation['branch_run']['summary']['phi_cover_ratio'] == 0.5
assert rotation['acceptance']['accepted'] is True
print('validate_v100_outputs: OK')
