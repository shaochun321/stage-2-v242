import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUMMARY = ROOT / 'stage1_negative_branch_seedflip_summary_v187.json'


def test_negative_branch_seedflip_summary_exists_and_flips():
    assert SUMMARY.exists()
    data = json.loads(SUMMARY.read_text(encoding='utf-8'))
    assert data['target_case'] == 'rotation_z_neg'
    assert data['seedflip_detected'] is True
    seeds = {row['seed']: row for row in data['seed_summary']}
    assert seeds[7]['dominant_failure_layer'] == 'interface_first'
    assert seeds[8]['dominant_failure_layer'] == 'readout_first'
