
from __future__ import annotations
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE if (BASE / 'stage1_historical_output_backfill_map_and_optional_extended_test_tier_audit_v122_analysis.json').exists() else BASE.parent
ANALYSIS = ROOT / 'stage1_historical_output_backfill_map_and_optional_extended_test_tier_audit_v122_analysis.json'


def load():
    return json.loads(ANALYSIS.read_text(encoding='utf-8'))


def test_v122_analysis_exists():
    assert ANALYSIS.exists()


def test_v122_collected_total():
    data = load()
    assert data['test_corpus']['collected_total'] == 266


def test_v122_backfill_paths():
    data = load()
    paths = {entry['path'] for entry in data['historical_output_backfill_map']['missing_output_roots']}
    assert 'outputs/mirror_temporal_bundle_protocol_r2' in paths
    assert 'outputs/process_summary_repeatability_r1' in paths


def test_v122_threshold_sensitive_tests_present():
    data = load()
    names = {entry['test'] for entry in data['historical_output_backfill_map']['threshold_sensitive_failures']}
    assert 'tests/test_step21_lineages.py::test_step21_external_family_bias_and_signed_lineage_projections' in names
    assert 'tests/test_step21_lineages.py::test_step21_propagation_tracks_preserve_transfer_smoothing_metadata' in names


def test_v122_tier_reading():
    data = load()
    tiers = data['optional_extended_test_tiers']
    assert 'tier_0_required_current_workspace' in tiers
    assert 'tier_3_historical_output_dependent' in tiers


def test_v122_do_not_overclaim_present():
    data = load()
    assert 'do_not_overclaim' in data['authoritative_reading']
