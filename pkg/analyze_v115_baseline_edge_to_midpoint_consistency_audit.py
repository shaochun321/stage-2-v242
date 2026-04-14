from __future__ import annotations
import json
from pathlib import Path
from reader_baseline_edge_to_midpoint_consistency_v115 import get_analysis

BASE = Path("/mnt/data")

def main() -> None:
    data = get_analysis()
    out = BASE / "stage1_baseline_edge_to_midpoint_consistency_audit_v115_analysis.json"
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False))
    print(data["authoritative_reading"])

if __name__ == "__main__":
    main()
