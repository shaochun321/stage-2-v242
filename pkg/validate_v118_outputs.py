from __future__ import annotations
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
if not (BASE / 'MANIFEST_v118.json').exists():
    BASE = Path('/mnt/data')
REQUIRED = [
    'STAGE1_BASELINE_BREAKPOINT_STABILITY_UNDER_SUBGRID_PERTURBATION_AUDIT_V118_REPORT.md',
    'stage1_baseline_breakpoint_stability_under_subgrid_perturbation_audit_v118_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v118.md',
    'MANIFEST_v118.json',
    'WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v118.md',
]

def main() -> None:
    missing = [name for name in REQUIRED if not (BASE / name).exists()]
    if missing:
        raise SystemExit('Missing: ' + ', '.join(missing))
    data = json.loads((BASE / 'stage1_baseline_breakpoint_stability_under_subgrid_perturbation_audit_v118_analysis.json').read_text())
    audit = data['breakpoint_stability_under_subgrid_perturbation_audit']
    assert audit['left_unique_argmax_x'] == 0.26
    assert audit['right_unique_argmax_x'] == 0.28
    assert audit['subgrid_breakpoint_stability_supported'] is True
    print('validate_v118_outputs: OK')

if __name__ == '__main__':
    main()
