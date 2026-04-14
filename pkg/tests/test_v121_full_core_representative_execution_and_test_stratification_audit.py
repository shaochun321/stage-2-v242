from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
if not (ROOT / 'tests').exists() and Path('/mnt/data/tests').exists():
    ROOT = Path('/mnt/data')


def load():
    return json.loads((ROOT / 'stage1_full_core_representative_execution_and_test_stratification_audit_v121_analysis.json').read_text(encoding='utf-8'))


def test_analysis_exists():
    assert (ROOT / 'stage1_full_core_representative_execution_and_test_stratification_audit_v121_analysis.json').exists()


def test_collected_total_present():
    data = load()
    assert data['test_corpus']['collected_total'] >= 250


def test_category_counts_have_branch_and_core():
    data = load()
    counts = data['test_corpus']['category_counts']
    assert counts['branch_audit'] > 0
    assert counts['core_execution'] > 0


def test_representative_core_subset_passes():
    data = load()
    assert all(r['returncode'] == 0 for r in data['representative_core_pass_subset'])


def test_localized_failures_are_recorded():
    data = load()
    fails = data['representative_localized_failures']
    assert any('step21_lineages' in r['file'] for r in fails)
    assert any('process_summary_atlas' in r['file'] for r in fails)


def test_do_not_overclaim_present():
    data = load()
    assert 'do_not_overclaim' in data['authoritative_reading']
