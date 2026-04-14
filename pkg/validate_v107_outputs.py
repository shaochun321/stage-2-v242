from __future__ import annotations
import json
from pathlib import Path

BASE = Path('/mnt/data')
required = [
    'STAGE1_BASELINE_ACCEPTED_BAND_WIDENING_AUDIT_V107_REPORT.md',
    'stage1_baseline_accepted_band_widening_audit_v107_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v107.md',
    'MANIFEST_v107.json',
]
missing = [name for name in required if not (BASE / name).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))

data = json.loads((BASE / 'stage1_baseline_accepted_band_widening_audit_v107_analysis.json').read_text())
summary = data['accepted_band_widening_audit']['summary']
assert summary['accepted_competition_shift_min'] == 0.22
assert summary['accepted_competition_shift_max'] == 0.32
assert abs(summary['accepted_band_width'] - 0.10) < 1e-9
print('validate_v107_outputs: OK')
