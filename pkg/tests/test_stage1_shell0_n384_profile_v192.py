from __future__ import annotations

import json
from pathlib import Path


def test_shell0_n384_profile_summary_exists_and_has_expected_headline() -> None:
    root = Path(__file__).resolve().parents[1]
    summary_path = root / 'outputs' / 'stage1_shell0_n384_profile_v192' / 'stage1_shell0_n384_profile_summary_v192.json'
    report_path = root / 'outputs' / 'stage1_shell0_n384_profile_v192' / 'stage1_shell0_n384_profile_report_v192.json'
    assert summary_path.exists()
    assert report_path.exists()
    summary = json.loads(summary_path.read_text(encoding='utf-8'))
    assert summary['n384_confirmed'] is True
    assert summary['cases_total'] == 4
    assert summary['all_max_shell_index_3'] is True
    assert summary['all_peak_force_band_outer'] is True
    assert summary['shell0_axial_flux_mean'] > summary['outer_axial_flux_mean']
    assert summary['shell0_outer_x_opposition_mean'] > 0.5
