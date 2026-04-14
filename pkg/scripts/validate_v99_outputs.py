from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
required = [
    'STAGE1_BOUNDED_READER_RUNTIME_EMULATOR_V99_REPORT.md',
    'stage1_bounded_reader_runtime_emulator_v99_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v99.md',
    'NEXT_CHAT_BOOTSTRAP_v99.txt',
    'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v99.md',
    'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v99.md',
    'BACKUP_AND_REJECTED_PATHS_STAGE1_v99.md',
    'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v99.md',
    'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v99.md',
    'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v99.md',
    'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v99.md',
    'RESIDUAL_CONDITION_ATLAS_STAGE1_v99.md',
    'READER_RUNTIME_EMULATOR_SPEC_STAGE1_v99.md',
    'READER_RUNTIME_STATE_MACHINES_STAGE1_v99.md',
    'READER_RUNTIME_ACCEPTANCE_AND_FAILURE_GATES_STAGE1_v99.md',
    'READER_RUNTIME_SELF_SUPERVISION_BOUNDARY_STAGE1_v99.md',
    'READER_RUNTIME_TRACE_EXAMPLES_STAGE1_v99.json',
    'READER_RUNTIME_EVENT_STREAMS_STAGE1_v99.json',
    'OUTPUT_FILE_TABLE_v99_BILINGUAL.md',
    'MANIFEST_v99.json',
]
missing = [name for name in required if not (ROOT / name).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))

data = json.loads((ROOT / 'stage1_bounded_reader_runtime_emulator_v99_analysis.json').read_text(encoding='utf-8'))
assert data['protocol'] == 'stage1_bounded_reader_runtime_emulator_v99'
base = data['runtime_emulator']['baseline_semantic_core_probe']
rot = data['runtime_emulator']['rotation_support_continuity_probe']
assert base['full_branch']['summary']['phi_cover_ratio'] == 0.0
assert base['delta']['conversion_ratio'] == 1.0
assert rot['full_branch']['summary']['phi_cover_ratio'] == 0.25
assert rot['delta']['phi_cover_gain'] == 0.25
assert rot['delta']['support_exit_reduction'] == 0.25
assert data['lineage']['stage2_status'] == 'closed'
print('validate_v99_outputs: OK')
