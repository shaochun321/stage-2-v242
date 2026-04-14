from __future__ import annotations

import json
from pathlib import Path

import reader_baseline_only_runtime_adjustment_v101 as v101

BASE = Path('/mnt/data')
OUT = BASE / 'stage1_baseline_only_bounded_runtime_adjustment_emulator_v101_analysis.json'

if __name__ == '__main__':
    analysis = v101.build_analysis()
    OUT.write_text(json.dumps(analysis, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(analysis['authoritative_reading'])
