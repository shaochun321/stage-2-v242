from __future__ import annotations
import json
from pathlib import Path

BASE = Path("/mnt/data")

def load():
    return json.loads((BASE / "stage1_baseline_edge_to_midpoint_consistency_audit_v115_analysis.json").read_text())

def test_analysis_exists():
    assert (BASE / "stage1_baseline_edge_to_midpoint_consistency_audit_v115_analysis.json").exists()

def test_zero_midpoint_affine_residual():
    data = load()
    assert data["edge_to_midpoint_consistency_audit"]["max_abs_midpoint_affine_residual"] == 0.0

def test_zero_half_step_slope_consistency_error():
    data = load()
    assert data["edge_to_midpoint_consistency_audit"]["max_abs_half_step_slope_consistency_error"] == 0.0

def test_every_interval_exact():
    data = load()
    rows = data["edge_to_midpoint_consistency_audit"]["interval_consistency_trace"]
    assert all(row["exact_half_step_consistency"] for row in rows)

def test_authoritative_phrase():
    data = load()
    assert "exactly edge-to-midpoint consistent" in data["authoritative_reading"]

def test_stage2_closed():
    data = load()
    assert data["lineage"]["stage2"] == "closed"
