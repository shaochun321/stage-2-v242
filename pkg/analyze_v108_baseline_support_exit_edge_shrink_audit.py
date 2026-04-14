from __future__ import annotations
import json
from pathlib import Path
BASE = Path('/mnt/data')
if __name__ == '__main__':
    data = json.loads((BASE/'stage1_baseline_support_exit_edge_shrink_audit_v108_analysis.json').read_text())
    print(data['authoritative_reading'])
