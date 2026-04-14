from __future__ import annotations

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ANALYSIS_PATH = BASE / 'stage1_full_core_reanchor_v119_analysis.json'
REPORT_PATH = BASE / 'STAGE1_FULL_CORE_REANCHOR_V119_REPORT.md'


def load_analysis() -> dict:
    return json.loads(ANALYSIS_PATH.read_text(encoding='utf-8'))


def main() -> None:
    data = load_analysis()
    print(data['authoritative_reading'])
    print('core presence:', all(data['core_presence'].values()))
    print('branch chain presence:', all(data['branch_chain_presence'].values()))
    print('report:', REPORT_PATH.name)


if __name__ == '__main__':
    main()
