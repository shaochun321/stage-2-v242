from __future__ import annotations
import json
from pathlib import Path

BASE = Path('/mnt/data')
OUT = BASE / 'stage1_baseline_accepted_band_widening_audit_v107_analysis.json'
if __name__ == '__main__':
    data = json.loads(OUT.read_text())
    print(data['authoritative_reading'])
