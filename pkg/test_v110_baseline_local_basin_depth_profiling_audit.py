from __future__ import annotations

from pathlib import Path
import json
from reader_baseline_local_basin_depth_profile_v110 import build_analysis, build_depth_profile


def test_profile_has_six_points():
    assert len(build_depth_profile()) == 6


def test_core_floor_is_two_point_flat_region():
    analysis = build_analysis()
    assert analysis['local_basin_depth_profile']['profile_reading']['core_floor_shifts'] == [0.26, 0.28]


def test_edges_are_shallower_than_core():
    pts = build_depth_profile()
    edge_scores = [p.normalized_depth_score for p in pts if p.basin_zone == 'lip_edge']
    core_scores = [p.normalized_depth_score for p in pts if p.basin_zone == 'flat_core_floor']
    assert max(edge_scores) < min(core_scores)


def test_margins_are_symmetric():
    pts = build_depth_profile()
    left = {p.competition_shift: p.first_failure_margin for p in pts}
    assert left[0.22] == left[0.32]
    assert left[0.24] == left[0.30]
    assert left[0.26] == left[0.28]


def test_json_written_shape():
    path = Path('/mnt/data/stage1_baseline_local_basin_depth_profiling_audit_v110_analysis.json')
    if path.exists():
        data = json.loads(path.read_text())
        assert data['status'] == 'local_basin_profile_confirms_short_flat_core_and_shallow_shoulders'


def test_all_points_stay_semantic_clean_inside_band():
    for p in build_depth_profile():
        assert p.semantic_error_ratio == 0.0
        assert p.accepted is True
