from __future__ import annotations

import json
from pathlib import Path

base = Path('/mnt/data')
required = [
    'STAGE1_BASELINE_LOCAL_BASIN_DEPTH_PROFILING_AUDIT_V110_REPORT.md',
    'stage1_baseline_local_basin_depth_profiling_audit_v110_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v110.md',
    'OUTPUT_FILE_TABLE_v110_BILINGUAL.md',
    'MANIFEST_v110.json',
]
missing = [f for f in required if not (base / f).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))

data = json.loads((base / 'stage1_baseline_local_basin_depth_profiling_audit_v110_analysis.json').read_text())
assert data['protocol'] == 'stage1_baseline_local_basin_depth_profiling_audit_v110'
pts = data['local_basin_depth_profile']['points']
assert len(pts) == 6
assert data['local_basin_depth_profile']['profile_reading']['core_floor_shifts'] == [0.26, 0.28]
print('validate_v110_outputs: OK')
