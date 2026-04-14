from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'outputs' / 'stage1_activation_transport_profile_v165' / 'stage1_activation_transport_profile_report_v165.json'
SUMMARY = ROOT / 'outputs' / 'stage1_activation_transport_profile_v165' / 'stage1_activation_transport_profile_summary_v165.json'


def test_v165_report_exists_and_covers_five_cases() -> None:
    assert REPORT.exists()
    data = json.loads(REPORT.read_text())
    assert data['suite'] == 'stage1_activation_transport_profile_v165'
    assert len(data['profiles']) == 5
    for profile in data['profiles']:
        assert len(profile['packets']) == 4
        for pkt in profile['packets']:
            assert set(['amplitude','persistence','support','recovery','transport_efficiency']).issubset(pkt.keys())


def test_v165_summary_tracks_preserved_vs_rewritten_items() -> None:
    summary = json.loads(SUMMARY.read_text())
    assert summary['cases_total'] == 5
    assert 'amplitude' in summary['preserved_items']
    assert 'location_kind' in summary['lossy_or_rewritten_items']
    assert summary['reader_reorganized_cases'] == 5
