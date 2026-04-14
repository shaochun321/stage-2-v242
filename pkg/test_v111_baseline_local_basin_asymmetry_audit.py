import json
from pathlib import Path

def load(): return json.loads(Path('/mnt/data/stage1_baseline_local_basin_asymmetry_audit_v111_analysis.json').read_text())

def test_exists(): assert Path('/mnt/data/stage1_baseline_local_basin_asymmetry_audit_v111_analysis.json').exists()

def test_center(): assert abs(load()['local_basin_asymmetry_audit']['center_shift']-0.27)<1e-9

def test_inner_zero():
    for p in load()['local_basin_asymmetry_audit']['inner_pairs']: assert p['pair_asymmetry_l1']==0.0

def test_outer_zero():
    for p in load()['local_basin_asymmetry_audit']['outer_reference_pairs']: assert p['pair_asymmetry_l1']==0.0

def test_status(): assert load()['status']=='sampled_local_basin_is_mirror_symmetric_about_center_0p27'

def test_next(): assert 'v112' in load()['next_default_step']
