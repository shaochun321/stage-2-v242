
from __future__ import annotations
import json
from pathlib import Path

BASE = Path('/mnt/data')
required = [
    'STAGE1_BASELINE_LOCAL_BASIN_CURVATURE_AUDIT_V112_REPORT.md',
    'stage1_baseline_local_basin_curvature_audit_v112_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v112.md',
    'MANIFEST_v112.json',
]
missing = [f for f in required if not (BASE / f).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))

data = json.loads((BASE / 'stage1_baseline_local_basin_curvature_audit_v112_analysis.json').read_text())
assert data['protocol'] == 'stage1_baseline_local_basin_curvature_audit_v112'
assert data['local_basin_curvature_audit']['smooth_parabola_supported'] is False
assert data['local_basin_curvature_audit']['core_transition_points'] == [0.26, 0.28]
print('validate_v112_outputs: OK')
