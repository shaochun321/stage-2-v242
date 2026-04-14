from __future__ import annotations
from pathlib import Path
import json

def _root() -> Path:
    here = Path(__file__).resolve().parent
    if (here / 'outputs').exists():
        return here
    fallback = Path('/mnt/data')
    if (fallback / 'outputs').exists():
        return fallback
    return here


def test_v125_localizes_divergence_to_family_inversion_field() -> None:
    root = _root()
    analysis = json.loads((root / 'stage1_translation_sign_source_evidence_field_divergence_audit_v125_analysis.json').read_text(encoding='utf-8'))
    fields = analysis['evidence_field_status']
    assert fields['family_wide_inversion_detected']['status'] == 'diverged'
    assert fields['family_wide_inversion_detected']['historical_expected'] is True
    assert fields['family_wide_inversion_detected']['current_actual'] is False


def test_v125_shell_shift_field_is_preserved() -> None:
    root = _root()
    analysis = json.loads((root / 'stage1_translation_sign_source_evidence_field_divergence_audit_v125_analysis.json').read_text(encoding='utf-8'))
    fields = analysis['evidence_field_status']
    assert fields['outer_shell_shift_detected']['status'] == 'preserved'
    assert fields['outer_shell_shift_detected']['current_actual'] is True


def test_v125_axis_and_mode_do_not_explain_failure() -> None:
    root = _root()
    analysis = json.loads((root / 'stage1_translation_sign_source_evidence_field_divergence_audit_v125_analysis.json').read_text(encoding='utf-8'))
    current = analysis['current_regenerated_audit']['evidence']
    assert current['axis_drift_detected'] is False
    assert current['active_mode_drift_detected'] is False


def test_v125_earliest_auditable_manifestation_remains_v123() -> None:
    root = _root()
    analysis = json.loads((root / 'stage1_translation_sign_source_evidence_field_divergence_audit_v125_analysis.json').read_text(encoding='utf-8'))
    assert analysis['authoritative_reading']['earliest_auditable_manifestation'] == 'v123'
