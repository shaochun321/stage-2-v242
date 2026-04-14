from __future__ import annotations
from pathlib import Path
import json

base = Path('/mnt/data')
required = [
    'STAGE1_BASELINE_OUTER_CLIFF_PROBING_AUDIT_V109_REPORT.md',
    'stage1_baseline_outer_cliff_probing_audit_v109_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v109.md',
    'MANIFEST_v109.json',
    'BASELINE_OUTER_CLIFF_PROBING_TRACE_STAGE1_v109.json',
]
missing = [f for f in required if not (base / f).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))
analysis = json.loads((base / 'stage1_baseline_outer_cliff_probing_audit_v109_analysis.json').read_text())
assert analysis['outer_cliff_probing_audit']['hidden_outer_shelf_found'] is False
assert analysis['outer_cliff_probing_audit']['full_cliff_reached_at_distance'] == 0.04
trace = json.loads((base / 'BASELINE_OUTER_CLIFF_PROBING_TRACE_STAGE1_v109.json').read_text())
assert trace['outer_probe_points']['left_probe_0.18']['phi_cover_ratio'] == 0.0
assert trace['outer_probe_points']['right_probe_0.36']['phi_cover_ratio'] == 0.0
print('validate_v109_outputs: OK')
