
from pathlib import Path
import json

base = Path('/mnt/data')
required = [
    'STAGE1_BASELINE_COMPETITION_VARIANTS_STRESS_AUDIT_V105_REPORT.md',
    'stage1_baseline_competition_variants_stress_audit_v105_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v105.md',
    'MANIFEST_v105.json',
]
missing = [f for f in required if not (base / f).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))
analysis = json.loads((base / 'stage1_baseline_competition_variants_stress_audit_v105_analysis.json').read_text(encoding='utf-8'))
summary = analysis['nearby_competition_variants_stress_audit']['summary']
assert summary['accepted_count'] == 4
assert summary['first_rejected_competition_shift'] == 0.32
assert analysis['nearby_competition_variants_stress_audit']['local_robustness_band']['is_one_point_accident'] is False
print('validate_v105_outputs: OK')
