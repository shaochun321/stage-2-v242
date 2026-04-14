from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def _load(name: str):
    for p in [ROOT / name, ROOT / 'outputs' / name]:
        if p.exists():
            return json.loads(p.read_text(encoding='utf-8'))
    raise FileNotFoundError(name)

def test_v193_freeze_and_entry_summary():
    data = _load('stage1_freeze_and_stage2_entry_summary_v193.json')
    assert data['stage1_freeze_ready'] is True
    assert data['stage2_entry_ready_if_no_new_failure_mode'] is True
    assert data['best_direct_driver_mean'] == 'vestibular_rotation_tangential_gain_cut'
    assert data['negative_branch_dominant_readout_subcomponent'] == 'classification_margin'
    assert data['negative_branch_small_margin_rescue_seed7'] is True
    assert data['shell0_first_strong_split_layer'] == 'mirror-shell/interface'
    assert data['final_stage1_freeze_version'] == 'v194'
