from __future__ import annotations

from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / 'src') not in sys.path:
    sys.path.insert(0, str(ROOT / 'src'))

from reader_baseline_support_exit_shrink_v106 import build_analysis


def test_analysis_exists() -> None:
    assert (ROOT / 'stage1_baseline_support_exit_shrink_micro_branch_v106_analysis.json').exists()


def test_centerline_support_exit_shrinks() -> None:
    data = build_analysis()
    before = data['support_exit_shrink_centerline']['before']
    after = data['support_exit_shrink_centerline']['after']
    assert after['support_exit_ratio'] < before['support_exit_ratio']


def test_centerline_phi_cover_improves() -> None:
    data = build_analysis()
    before = data['support_exit_shrink_centerline']['before']
    after = data['support_exit_shrink_centerline']['after']
    assert after['phi_cover_ratio'] > before['phi_cover_ratio']


def test_semantic_miss_stays_zero_at_center() -> None:
    data = build_analysis()
    assert data['support_exit_shrink_centerline']['after']['semantic_error_ratio'] == 0.0


def test_band_not_widened() -> None:
    data = build_analysis()
    assert data['accepted_band_summary']['band_widened_vs_v105'] is False


def test_trace_has_five_points() -> None:
    data = json.loads((ROOT / 'BASELINE_SUPPORT_EXIT_SHRINK_BRANCH_TRACE_STAGE1_v106.json').read_text())
    assert len(data['trace_points']) == 5
