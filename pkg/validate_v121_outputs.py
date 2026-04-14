from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
if not (ROOT / 'tests').exists() and Path('/mnt/data/tests').exists():
    ROOT = Path('/mnt/data')

required = [
    'STAGE1_FULL_CORE_REPRESENTATIVE_EXECUTION_AND_TEST_STRATIFICATION_AUDIT_V121_REPORT.md',
    'stage1_full_core_representative_execution_and_test_stratification_audit_v121_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v121.md',
    'MANIFEST_v121.json',
    'START_HERE_STAGE1_v121.md',
]
missing = [f for f in required if not (ROOT / f).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))

data = json.loads((ROOT / 'stage1_full_core_representative_execution_and_test_stratification_audit_v121_analysis.json').read_text(encoding='utf-8'))
assert data['test_corpus']['collected_total'] >= 250
assert data['current_workspace_reading']['full_core_importable'] is True
assert data['current_workspace_reading']['current_branch_chain_v116_to_v120_runnable'] is True
assert len(data['representative_core_pass_subset']) >= 5
assert len(data['representative_localized_failures']) >= 3
print('validate_v121_outputs: OK')
