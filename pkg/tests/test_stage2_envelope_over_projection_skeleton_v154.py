from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from cell_sphere_core.stage2.envelope import (
    alignment_gap,
    build_projection_envelope_trace,
    centroid,
    normalized_entropy,
    shell_mass_from_readout,
    smooth_shell_mass,
    summarize_projection_envelope_trace,
)


def _sample_rows():
    process_row = {
        'time': 0.1,
        'stimulus_mode': 'translation',
        'stimulus_active': True,
        'motion_class': 'translation',
        'dipole_ratio': 0.92,
        'static_index': 0.12,
    }
    readout_row = {
        'translation_channel': 0.78,
        'rotation_channel': 0.10,
        'static_channel': 0.08,
        'readout_class': 'translation',
        'shell_responses': [
            {'shell': 'shell_0_reference', 'response': 0.18, 'role': 'stable'},
            {'shell': 'shell_1_translation', 'response': 0.82, 'role': 'translation'},
            {'shell': 'shell_2_rotation', 'response': 0.09, 'role': 'rotation'},
            {'shell': 'shell_3_transition', 'response': 0.05, 'role': 'transition'},
        ],
    }
    interface_row = {
        'interface_class': 'translation',
        'aggregate_channels': {
            'translation': 0.74,
            'rotation': 0.12,
            'static': 0.11,
            'event': 0.06,
            'magnitude': 0.70,
            'polarity_abs': 0.66,
        },
        'direction_vector': [1.0, 0.0, 0.0],
    }
    return process_row, readout_row, interface_row


def test_shell_smoothing_preserves_mass():
    _, readout_row, _ = _sample_rows()
    discrete = shell_mass_from_readout(readout_row)
    smoothed = smooth_shell_mass(discrete, sigma=0.9)
    assert abs(float(discrete.sum()) - float(smoothed.sum())) < 1e-6
    assert centroid(smoothed) > 0.0
    assert 0.0 <= normalized_entropy(smoothed) <= 1.0


def test_alignment_gap_is_small_for_aligned_rows():
    process_row, readout_row, interface_row = _sample_rows()
    gap = alignment_gap(process_row, readout_row, interface_row)
    assert gap < 0.35


def test_build_and_summarize_envelope_trace():
    process_row, readout_row, interface_row = _sample_rows()
    trace = build_projection_envelope_trace([process_row], [readout_row], [interface_row])
    assert len(trace) == 1
    row = trace[0]
    assert row['readout_class'] == 'translation'
    assert row['interface_class'] == 'translation'
    assert row['smoothed_centroid'] > 0.0
    summary = summarize_projection_envelope_trace(trace)
    assert summary['num_samples'] == 1
    assert summary['dominant_interface_class'] == 'translation'


def test_protocol_script_runs(tmp_path: Path):
    outdir = tmp_path / 'out'
    repo = Path(__file__).resolve().parents[1]
    env = dict(PYTHONPATH=str(repo / 'src'))
    cmd = [
        sys.executable,
        str(repo / 'scripts' / 'run_stage2_envelope_over_projection_skeleton_v154.py'),
        '--scales',
        '24',
        '--t-end',
        '0.04',
        '--dt',
        '0.0015',
        '--outdir',
        str(outdir),
    ]
    completed = subprocess.run(cmd, check=True, capture_output=True, text=True, env=env)
    assert '协议报告' in completed.stdout
    report = json.loads((outdir / 'stage2_envelope_over_projection_skeleton_report_v154.json').read_text(encoding='utf-8'))
    assert '24' in report['scales']
    for case_name in ('translation_x_pos', 'translation_x_neg'):
        case = report['scales']['24'][case_name]
        assert case['process_motion_class'] in {'translation', 'mixed', 'rotation', 'static'}
        assert case['readout_class'] in {'translation', 'mixed', 'static', 'rotation'}
        assert case['interface_class'] in {'translation', 'mixed', 'static', 'rotation'}
        assert 'envelope_summary' in case
