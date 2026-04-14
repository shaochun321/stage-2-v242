import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def test_controlled_split_multiseed_builds_and_prefers_vestibular_cut() -> None:
    outdir = ROOT / 'outputs' / 'stage1_controlled_split_multiseed_v184'
    summary_path = outdir / 'stage1_controlled_split_multiseed_summary_v184.json'
    if not summary_path.exists():
        subprocess.run([sys.executable, str(ROOT / 'scripts' / 'run_stage1_controlled_split_multiseed_v184.py')], check=True, cwd=ROOT, env={**dict(PYTHONPATH=str(ROOT / 'src')), **dict()})
    summary = json.loads(summary_path.read_text())
    assert summary['seeds'] == [7, 8]
    assert summary['best_direct_driver_mean'] == 'vestibular_rotation_tangential_gain_cut'
    preload = next(r for r in summary['interventions_mean'] if r['intervention'] == 'preload_background_cut')
    vestibular = next(r for r in summary['interventions_mean'] if r['intervention'] == 'vestibular_rotation_tangential_gain_cut')
    assert vestibular['mean_readout_shell_virtualization_drop'] > preload['mean_readout_shell_virtualization_drop']
    assert vestibular['mean_interface_protocol_transport_drop'] > preload['mean_interface_protocol_transport_drop']
