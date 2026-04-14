from __future__ import annotations

import json
from pathlib import Path


def test_v191_report_and_summary_exist_and_are_bounded() -> None:
    root = Path(__file__).resolve().parents[1]
    report = json.loads((root / 'stage1_milestone_spine_and_finish_line_report_v191.json').read_text(encoding='utf-8'))
    summary = json.loads((root / 'stage1_milestone_spine_and_finish_line_summary_v191.json').read_text(encoding='utf-8'))

    assert report['version'] == 'v191'
    assert summary['version'] == 'v191'
    assert report['recommendation']['accept_user_suggestion_partially'] is True
    assert report['remaining_version_budget_after_v191'] <= 3
    assert len(report['milestone_spine']) >= 8
    assert summary['important_node_overlay_added'] is True
