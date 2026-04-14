from __future__ import annotations
import json
from pathlib import Path
BASE = Path(__file__).resolve().parent
ROOT = BASE if (BASE/'stage1_historical_output_backfill_execution_audit_v123_analysis.json').exists() else Path('/mnt/data')

def test_v123_analysis_exists():
    assert (ROOT/'stage1_historical_output_backfill_execution_audit_v123_analysis.json').exists()

def test_v123_atlas_backfilled():
    data = json.loads((ROOT/'stage1_historical_output_backfill_execution_audit_v123_analysis.json').read_text())
    assert data['backfill_targets']['mirror_temporal_bundle_protocol_r2']['exists'] is True
    assert data['diagnosis']['atlas_tier'] == 'backfilled_and_green'

def test_v123_repeatability_backfilled():
    data = json.loads((ROOT/'stage1_historical_output_backfill_execution_audit_v123_analysis.json').read_text())
    assert data['repeatability_contracts']['passed'] is True
    assert data['polarity_calibration_contracts']['passed'] is True

def test_v123_translation_sign_source_still_blocked_semantically():
    data = json.loads((ROOT/'stage1_historical_output_backfill_execution_audit_v123_analysis.json').read_text())
    assert data['translation_sign_source_contracts']['passed'] is False
    assert data['translation_sign_source_inferred_primary_source'] == 'undetermined'
    assert data['diagnosis']['translation_sign_source_tier'] == 'blocked_by_semantic_nonreproduction_not_missing_directory'
