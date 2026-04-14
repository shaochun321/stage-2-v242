from __future__ import annotations
import json
from pathlib import Path
from typing import Dict, Any

BASE = Path('/mnt/data')

def load_analysis() -> Dict[str, Any]:
    return json.loads((BASE / 'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json').read_text())

def main() -> Dict[str, Any]:
    data = load_analysis()
    return data['local_basin_smoothness_and_interpolation_audit']

if __name__ == '__main__':
    print(json.dumps(main(), ensure_ascii=False, indent=2))
