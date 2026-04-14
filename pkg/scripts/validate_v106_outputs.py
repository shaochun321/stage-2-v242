from __future__ import annotations

from pathlib import Path
import json

BASE = Path(__file__).resolve().parent
REQUIRED = [
    'STAGE1_BASELINE_SUPPORT_EXIT_SHRINK_MICRO_BRANCH_V106_REPORT.md',
    'stage1_baseline_support_exit_shrink_micro_branch_v106_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v106.md',
    'MANIFEST_v106.json',
]


def main() -> None:
    missing = [name for name in REQUIRED if not (BASE / name).exists()]
    if missing:
        raise SystemExit('Missing: ' + ', '.join(missing))
    data = json.loads((BASE / 'stage1_baseline_support_exit_shrink_micro_branch_v106_analysis.json').read_text())
    center = data['support_exit_shrink_centerline']
    assert center['after']['semantic_error_ratio'] == 0.0
    assert center['after']['support_exit_ratio'] < center['before']['support_exit_ratio']
    assert center['after']['stable_cover_windows'] > center['before']['stable_cover_windows']
    assert data['accepted_band_summary']['band_widened_vs_v105'] is False
    print('validate_v106_outputs: OK')


if __name__ == '__main__':
    main()
