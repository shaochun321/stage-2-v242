
from __future__ import annotations
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
SRC = BASE / 'stage1_historical_output_backfill_map_and_optional_extended_test_tier_audit_v122_analysis.json'
OUT = BASE / 'STAGE1_HISTORICAL_OUTPUT_BACKFILL_MAP_AND_OPTIONAL_EXTENDED_TEST_TIER_AUDIT_V122_REPORT.md'


def main() -> None:
    data = json.loads(SRC.read_text(encoding='utf-8'))
    print(data['authoritative_reading']['main_result'])
    assert OUT.exists(), f'Missing report: {OUT}'


if __name__ == '__main__':
    main()
