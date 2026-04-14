from __future__ import annotations
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
if not (BASE / 'MANIFEST_v116.json').exists():
    BASE = Path('/mnt/data')
REQUIRED = [
    'STAGE1_BASELINE_QUARTER_STEP_LOCAL_BASIN_PROBING_AUDIT_V116_REPORT.md',
    'stage1_baseline_quarter_step_local_basin_probing_audit_v116_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v116.md',
    'MANIFEST_v116.json',
]

def main() -> None:
    missing = [name for name in REQUIRED if not (BASE / name).exists()]
    if missing:
        raise SystemExit('Missing: ' + ', '.join(missing))
    data = json.loads((BASE / 'stage1_baseline_quarter_step_local_basin_probing_audit_v116_analysis.json').read_text())
    audit = data['quarter_step_local_basin_probing_audit']
    assert audit['max_abs_quarter_step_affine_residual'] == 0.0
    assert audit['three_scale_consistency_supported'] is True
    print('validate_v116_outputs: OK')

if __name__ == '__main__':
    main()
