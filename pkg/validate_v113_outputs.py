from __future__ import annotations
import json
from pathlib import Path

BASE = Path('/mnt/data')
required = [
    'STAGE1_BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_AUDIT_V113_REPORT.md',
    'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v113.md',
    'MANIFEST_v113.json',
]
missing = [f for f in required if not (BASE / f).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))

data = json.loads((BASE / 'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json').read_text())
assert data['protocol'] == 'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113'
assert data['local_basin_smoothness_and_interpolation_audit']['continuity_supported'] is True
assert data['local_basin_smoothness_and_interpolation_audit']['c1_smoothness_supported'] is False
assert data['local_basin_smoothness_and_interpolation_audit']['piecewise_affine_interpolant']['exact_sample_fit'] is True
print('validate_v113_outputs: OK')
