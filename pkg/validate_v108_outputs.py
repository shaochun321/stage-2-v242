from __future__ import annotations
import json
from pathlib import Path
BASE = Path('/mnt/data')
required = [
    'STAGE1_BASELINE_SUPPORT_EXIT_EDGE_SHRINK_AUDIT_V108_REPORT.md',
    'stage1_baseline_support_exit_edge_shrink_audit_v108_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v108.md',
    'MANIFEST_v108.json',
]
missing = [name for name in required if not (BASE / name).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))
data = json.loads((BASE / 'stage1_baseline_support_exit_edge_shrink_audit_v108_analysis.json').read_text())
summary = data['support_exit_edge_shrink_audit']['summary']
assert summary['accepted_competition_shift_min'] == 0.22
assert summary['accepted_competition_shift_max'] == 0.32
assert summary['band_widened_vs_v107'] is False
assert summary['left_edge_support_exit_before_after'] == [0.6, 0.4]
assert summary['right_edge_support_exit_before_after'] == [0.6, 0.4]
print('validate_v108_outputs: OK')
