import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def test_controlled_split_builds_and_prefers_vestibular_cut(tmp_path: Path) -> None:
    outdir = ROOT / 'outputs' / 'stage1_controlled_split_v183'
    if not (outdir / 'stage1_controlled_split_summary_v183.json').exists():
        subprocess.run([sys.executable, str(ROOT / 'scripts' / 'run_stage1_controlled_split_v183.py')], check=True, cwd=ROOT, env={**dict(PYTHONPATH=str(ROOT / 'src')), **dict()})
    summary = json.loads((outdir / 'stage1_controlled_split_summary_v183.json').read_text())
    assert summary['best_direct_downstream_split'] == 'vestibular_rotation_tangential_gain_cut'
    preload = next(r for r in summary['interventions'] if r['intervention'] == 'preload_background_cut')
    vestibular = next(r for r in summary['interventions'] if r['intervention'] == 'vestibular_rotation_tangential_gain_cut')
    assert vestibular['readout_shell_virtualization_drop'] > preload['readout_shell_virtualization_drop']
    assert vestibular['interface_protocol_transport_drop'] > preload['interface_protocol_transport_drop']
