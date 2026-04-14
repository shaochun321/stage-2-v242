
from __future__ import annotations
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
REQUIRED = [
    'START_HERE_STAGE1_v122.md',
    'PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v122.md',
    'STAGE1_HISTORICAL_OUTPUT_BACKFILL_MAP_AND_OPTIONAL_EXTENDED_TEST_TIER_AUDIT_V122_REPORT.md',
    'stage1_historical_output_backfill_map_and_optional_extended_test_tier_audit_v122_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v122.md',
    'OUTPUT_FILE_TABLE_v122_BILINGUAL.md',
    'MANIFEST_v122.json',
]


def main() -> None:
    missing = [name for name in REQUIRED if not (BASE / name).exists()]
    if missing:
        raise SystemExit('Missing: ' + ', '.join(missing))
    data = json.loads((BASE / 'stage1_historical_output_backfill_map_and_optional_extended_test_tier_audit_v122_analysis.json').read_text(encoding='utf-8'))
    assert data['test_corpus']['collected_total'] == 266
    assert len(data['historical_output_backfill_map']['missing_output_roots']) == 2
    assert len(data['historical_output_backfill_map']['threshold_sensitive_failures']) == 2
    print('validate_v122_outputs: OK')


if __name__ == '__main__':
    main()
