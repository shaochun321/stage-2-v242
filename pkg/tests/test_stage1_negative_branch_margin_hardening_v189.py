from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
for candidate in (ROOT, ROOT / 'src'):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from scripts.run_stage1_negative_branch_margin_hardening_v189 import main  # noqa: E402


def test_v189_margin_hardening_outputs_and_rescue() -> None:
    main()
    summary_path = ROOT / 'outputs' / 'stage1_negative_branch_margin_hardening_v189' / 'stage1_negative_branch_margin_hardening_summary_v189.json'
    assert summary_path.exists()
    summary = json.loads(summary_path.read_text())
    assert summary['target_case'] == 'rotation_z_neg'
    assert summary['seedwise_original_labels']['7'] == 'translation'
    assert summary['seedwise_mild_rotation_rescue']['7'] is True
    assert summary['seedwise_strong_labels']['7'] == 'rotation'
    assert summary['mean_strong_shell_virtualization_gain'] <= 0.02
