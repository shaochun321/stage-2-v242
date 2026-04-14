from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.origin_family import compute_origin_state, build_origin_family_trace, summarize_origin_family_trace


def _frame(origin=(0.0,0.0,0.0), origin_type='inner_anchor_center'):
    return {
        'time': 0.0,
        'stimulus': {'mode': 'translation', 'active': True},
        'reference_frame': {'origin_type': origin_type, 'origin': list(origin)},
        'layers': [
            {'band_index': 0, 'rest_mean_radius': 0.1, 'nodes': [
                {'pos_abs': [0.1, 0.0, 0.0], 'v_r': 0.2, 'u_r': 0.05, 'force_density': 0.1, 'gate_signal': 0.0},
                {'pos_abs': [-0.05, 0.0, 0.0], 'v_r': -0.1, 'u_r': 0.03, 'force_density': 0.08, 'gate_signal': 0.0},
            ]},
            {'band_index': 1, 'rest_mean_radius': 0.2, 'nodes': [
                {'pos_abs': [0.3, 0.0, 0.0], 'v_r': 0.35, 'u_r': 0.08, 'force_density': 0.12, 'gate_signal': 0.02},
            ]},
        ],
    }


def test_origin_state_has_confidence_and_gaps():
    state = compute_origin_state(_frame())
    assert 0.0 <= state.confidence <= 1.0
    assert state.chart_information_gap >= 0.0
    assert state.physical_information_gap >= 0.0
    assert len(state.center) == 3


def test_origin_family_trace_keeps_memory():
    trace = build_origin_family_trace([_frame(origin=(0.0,0.0,0.0)), _frame(origin=(0.2,0.0,0.0), origin_type='global_centroid')], memory_lambda=0.3)
    assert len(trace) == 2
    first = trace[0]['center'][0]
    second = trace[1]['center'][0]
    assert second != first
    assert trace[1]['mode'] == 'global_centroid'


def test_origin_family_summary_counts_rows():
    summary = summarize_origin_family_trace(build_origin_family_trace([_frame(), _frame()]))
    assert summary['num_samples'] == 2
    assert summary['mean_confidence'] >= 0.0
