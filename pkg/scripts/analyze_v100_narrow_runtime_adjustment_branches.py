from __future__ import annotations

import json
from pathlib import Path

import reader_runtime_adjustment_branches_v100 as v100

BASE = Path(__file__).resolve().parent
OUT = BASE / 'stage1_narrow_runtime_adjustment_branches_v100_analysis.json'


def main() -> None:
    analysis = v100.build_analysis()
    OUT.write_text(json.dumps(analysis, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(analysis['authoritative_reading'])


if __name__ == '__main__':
    main()
