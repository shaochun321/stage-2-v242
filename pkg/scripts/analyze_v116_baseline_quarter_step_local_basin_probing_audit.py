from __future__ import annotations
import json
from pathlib import Path
from reader_baseline_quarter_step_local_basin_probing_v116 import get_analysis

BASE = Path(__file__).resolve().parent
if not (BASE / 'reader_baseline_quarter_step_local_basin_probing_v116.py').exists():
    BASE = Path('/mnt/data')

def main() -> None:
    analysis = get_analysis()
    (BASE / 'stage1_baseline_quarter_step_local_basin_probing_audit_v116_analysis.json').write_text(json.dumps(analysis, indent=2, ensure_ascii=False), encoding='utf-8')
    print(analysis['authoritative_reading'])

if __name__ == '__main__':
    main()
