from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'outputs' / 'stage1_activation_component_profile_v166' / 'stage1_activation_component_profile_report_v166.json'
SUMMARY = ROOT / 'outputs' / 'stage1_activation_component_profile_v166' / 'stage1_activation_component_profile_summary_v166.json'


def test_v166_report_exists_and_has_component_packets() -> None:
    assert REPORT.exists()
    data = json.loads(REPORT.read_text())
    assert data['suite'] == 'stage1_activation_component_profile_v166'
    assert len(data['profiles']) == 5
    for profile in data['profiles']:
        assert len(profile['packets']) == 4
        for pkt in profile['packets']:
            assert 'components' in pkt
            assert 'primary_component' in pkt
            assert 'stage_role' in pkt


def test_v166_summary_separates_body_native_and_reader_components() -> None:
    summary = json.loads(SUMMARY.read_text())
    assert summary['cases_total'] == 5
    assert 'reader_reorganization_boundary' in summary
    assert 'motion_flow' in summary['dominant_body_native_components'] or 'stress_load' in summary['dominant_body_native_components']
    assert 'protocol_transport' in summary['dominant_reader_components'] or 'channelization' in summary['dominant_reader_components']
