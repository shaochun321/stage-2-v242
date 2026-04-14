from __future__ import annotations
import json
from reader_baseline_window_consolidation_stress_audit_v102 import build_analysis

if __name__ == '__main__':
    print(json.dumps(build_analysis(), indent=2, ensure_ascii=False))
