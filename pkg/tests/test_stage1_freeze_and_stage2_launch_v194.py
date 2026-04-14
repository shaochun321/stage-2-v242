from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def _load(name: str):
    for p in [ROOT / name, ROOT / 'outputs' / 'stage1_freeze_and_stage2_launch_v194' / name, ROOT / 'outputs' / name]:
        if p.exists():
            return json.loads(p.read_text(encoding='utf-8'))
    raise FileNotFoundError(name)

def test_v194_freeze_and_launch_summary_and_stage2_map():
    summary = _load('stage1_freeze_and_stage2_launch_summary_v194.json')
    launch_map = _load('stage2_minimal_launch_map_v194.json')
    overlay = _load('stage1_source_tag_overlay_v194.json')
    assert summary['stage1_frozen'] is True
    assert summary['stage2_launch_ready'] is True
    assert summary['best_direct_driver_mean'] == 'vestibular_rotation_tangential_gain_cut'
    assert summary['negative_branch_dominant_readout_subcomponent'] == 'classification_margin'
    assert summary['shell0_first_strong_split_layer'] == 'mirror-shell/interface'
    assert summary['final_transition_version'] == 'v194'
    assert launch_map['launch_mode'] == 'parallel_branch_only'
    assert launch_map['existing_validations']['stage2_pytest_result'] == '7 passed'
    assert 'classification_margin' in overlay['reader_reorganized_objects']
    assert 'ground_contact_legacy' in overlay['legacy_or_historical_preference_tags']
