from __future__ import annotations
import json
from pathlib import Path

BASE = Path("/mnt/data")

required = [
    "STAGE1_BASELINE_EDGE_TO_MIDPOINT_CONSISTENCY_AUDIT_V115_REPORT.md",
    "stage1_baseline_edge_to_midpoint_consistency_audit_v115_analysis.json",
    "PROJECT_HANDOFF_STAGE1_v115.md",
    "MANIFEST_v115.json",
]

def main() -> None:
    missing = [name for name in required if not (BASE / name).exists()]
    if missing:
        raise SystemExit("Missing: " + ", ".join(missing))
    data = json.loads((BASE / "stage1_baseline_edge_to_midpoint_consistency_audit_v115_analysis.json").read_text())
    audit = data["edge_to_midpoint_consistency_audit"]
    assert audit["max_abs_midpoint_affine_residual"] == 0.0
    assert audit["max_abs_half_step_slope_consistency_error"] == 0.0
    assert audit["piecewise_affine_two_scale_consistency_supported"] is True
    print("validate_v115_outputs: OK")

if __name__ == "__main__":
    main()
