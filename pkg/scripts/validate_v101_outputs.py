from __future__ import annotations

import json
from pathlib import Path

BASE = Path('/mnt/data')
REQUIRED = [
    'PROJECT_HANDOFF_STAGE1_v101.md',
    'NEXT_CHAT_BOOTSTRAP_v101.txt',
    'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v101.md',
    'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v101.md',
    'BACKUP_AND_REJECTED_PATHS_STAGE1_v101.md',
    'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v101.md',
    'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v101.md',
    'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v101.md',
    'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v101.md',
    'RESIDUAL_CONDITION_ATLAS_STAGE1_v101.md',
    'STAGE1_BASELINE_ONLY_BOUNDED_RUNTIME_ADJUSTMENT_EMULATOR_V101_REPORT.md',
    'stage1_baseline_only_bounded_runtime_adjustment_emulator_v101_analysis.json',
    'READER_BASELINE_ONLY_RUNTIME_ADJUSTMENT_SPEC_STAGE1_v101.md',
    'READER_BASELINE_ONLY_ACCEPTANCE_MATRIX_STAGE1_v101.md',
    'BASELINE_ONLY_RUNTIME_ADJUSTMENT_TRACE_STAGE1_v101.json',
    'BASELINE_ROTATION_STATUS_EXPLANATION_STAGE1_v101.md',
    'MANIFEST_v101.json',
    'OUTPUT_FILE_TABLE_v101_BILINGUAL.md',
    'analyze_v101_baseline_only_bounded_runtime_adjustment_emulator.py',
    'build_v101_all.py',
    'validate_v101_outputs.py',
    'test_v101_baseline_only_bounded_runtime_adjustment_emulator.py',
    'reader_baseline_only_runtime_adjustment_v101.py',
    'cell_sphere_core_stage1_restart_full_v101.zip',
    'cell_sphere_core_stage1_handoff_bundle_v101.zip',
    'cell_sphere_core_stage1_reports_only_v101.zip',
    'cell_sphere_core_stage1_reanalysis_inputs_v101.zip',
]
missing = [name for name in REQUIRED if not (BASE / name).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))

data = json.loads((BASE / 'stage1_baseline_only_bounded_runtime_adjustment_emulator_v101_analysis.json').read_text(encoding='utf-8'))
branch = data['baseline_only_runtime_adjustment']
assert branch['branch_run']['summary']['phi_cover_ratio'] == 0.4
assert branch['branch_run']['summary']['semantic_error_ratio'] == 0.0
assert branch['branch_run']['summary']['support_exit_ratio'] == 0.6
assert branch['delta_vs_v100_baseline_branch']['stable_cover_windows'] == 2
assert branch['acceptance']['accepted'] is True
print('validate_v101_outputs: OK')
