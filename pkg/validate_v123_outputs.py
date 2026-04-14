from __future__ import annotations
from pathlib import Path
import json
BASE = Path('.') if Path('STAGE1_HISTORICAL_OUTPUT_BACKFILL_EXECUTION_AUDIT_V123_REPORT.md').exists() else Path('/mnt/data')
required = [
 'STAGE1_HISTORICAL_OUTPUT_BACKFILL_EXECUTION_AUDIT_V123_REPORT.md',
 'stage1_historical_output_backfill_execution_audit_v123_analysis.json',
 'PROJECT_HANDOFF_STAGE1_v123.md',
 'MANIFEST_v123.json',
]
missing = [f for f in required if not (BASE/f).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))
data = json.loads((BASE/'stage1_historical_output_backfill_execution_audit_v123_analysis.json').read_text())
assert data['backfill_targets']['mirror_temporal_bundle_protocol_r2']['exists'] is True
assert data['diagnosis']['atlas_tier'] == 'backfilled_and_green'
print('validate_v123_outputs: OK')
