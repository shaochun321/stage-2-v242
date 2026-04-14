from __future__ import annotations
import json
from pathlib import Path

BASE = Path('/mnt/data')
required = [
    'STAGE1_BASELINE_WINDOW_CONSOLIDATION_STRESS_AUDIT_V102_REPORT.md',
    'stage1_baseline_window_consolidation_stress_audit_v102_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v102.md',
    'MANIFEST_v102.json',
    'RESIDUAL_CLASSIFICATION_PLAIN_LANGUAGE_GUIDE_STAGE1_v102.md',
]
missing = [f for f in required if not (BASE / f).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))

data = json.loads((BASE / 'stage1_baseline_window_consolidation_stress_audit_v102_analysis.json').read_text(encoding='utf-8'))
assert data['stress_audit_summary']['mild_accept_count'] == 5
assert data['stress_audit_summary']['hard_wall_accepted'] is False
assert data['acceptance']['accepted'] is True
print('validate_v102_outputs: OK')
