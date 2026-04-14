from __future__ import annotations
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
REQUIRED = [
    'STAGE1_BASELINE_LOCAL_BASIN_BREAKPOINT_LOCALIZATION_AUDIT_V117_REPORT.md',
    'stage1_baseline_local_basin_breakpoint_localization_audit_v117_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v117.md',
    'MANIFEST_v117.json',
    'WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v117.md',
]

def main() -> None:
    missing = [name for name in REQUIRED if not (BASE / name).exists()]
    if missing:
        raise SystemExit('Missing: ' + ', '.join(missing))
    data = json.loads((BASE / 'stage1_baseline_local_basin_breakpoint_localization_audit_v117_analysis.json').read_text())
    audit = data['breakpoint_localization_audit']
    assert audit['left_breakpoint_estimate'] == 0.26
    assert audit['right_breakpoint_estimate'] == 0.28
    assert audit['flat_core_detected'] is True
    assert audit['piecewise_affine_breakpoint_model_supported'] is True
    print('validate_v117_outputs: OK')

if __name__ == '__main__':
    main()
