import json
from pathlib import Path
base = Path('/mnt/data')
required = [
    'STAGE1_BASELINE_SEMANTIC_SEPARATOR_TIGHTENING_BRANCH_V103_REPORT.md',
    'stage1_baseline_semantic_separator_tightening_branch_v103_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v103.md',
    'MANIFEST_v103.json',
    'RESIDUAL_CLASSIFICATION_CASE_EXAMPLE_ATLAS_STAGE1_v103.md',
    'BASELINE_HARD_WALL_PARTIAL_RESCUE_DIAGNOSIS_STAGE1_v103.md',
]
missing = [f for f in required if not (base / f).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))
data = json.loads((base / 'stage1_baseline_semantic_separator_tightening_branch_v103_analysis.json').read_text())
branch = data['baseline_semantic_separator_tightening_branch']
assert branch['summary']['mild_scenarios_accepted'] == '4 / 4'
assert branch['summary']['hard_wall_phi_cover_ratio'] == 0.2
assert branch['summary']['hard_wall_semantic_error_ratio'] == 0.2
assert branch['summary']['hard_wall_stable_cover_windows'] == 1
assert branch['acceptance']['global_branch_accepted'] is False
print('validate_v103_outputs: OK')
