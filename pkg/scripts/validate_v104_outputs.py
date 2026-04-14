import json
from pathlib import Path
base = Path('/mnt/data')
required = [
    'STAGE1_BASELINE_COMPETITION_GATE_DECOUPLING_MICRO_BRANCH_V104_REPORT.md',
    'stage1_baseline_competition_gate_decoupling_micro_branch_v104_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v104.md',
    'MANIFEST_v104.json'
]
missing = [f for f in required if not (base / f).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))
data = json.loads((base/'stage1_baseline_competition_gate_decoupling_micro_branch_v104_analysis.json').read_text())
branch = data['baseline_competition_gate_decoupling_micro_branch']['hard_wall_trace'][0]['branch_metrics']
assert branch['phi_cover_ratio'] == 0.4
assert branch['semantic_error_ratio'] == 0.0
assert branch['stable_cover_windows'] == 2
assert branch['accepted'] is True
print('validate_v104_outputs: OK')
