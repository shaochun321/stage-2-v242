from __future__ import annotations

from cell_sphere_core.stage2.origin_audit import classify_origin_effect, fuse_origin_reports, summarize_origin_aware_audit


def test_classify_representation_rewrite_dominant_when_center_family_is_stable_but_upper_layers_flip() -> None:
    label, rationale = classify_origin_effect(origin_shift_norm=0.012, process_changed=True, readout_changed=True, interface_changed=False, alignment_gap_delta=-0.14, chart_information_gap_delta=0.0, confidence_delta=0.0)
    assert label == 'representation_rewrite_dominant'
    assert 'origin family remains effectively stable' in rationale


def test_classify_stable_under_origin_change_when_nothing_moves() -> None:
    label, _ = classify_origin_effect(origin_shift_norm=0.004, process_changed=False, readout_changed=False, interface_changed=False, alignment_gap_delta=-0.01, chart_information_gap_delta=0.0, confidence_delta=0.0)
    assert label == 'stable_under_origin_change'


def test_fuse_origin_reports_prefers_representation_rewrite_for_current_v155_v156_shape() -> None:
    v155 = [{'scale': '384', 'seed': 'seed_7', 'case': 'translation_x_neg', 'origin_shift_norm': 0.013, 'process_changed': True, 'readout_changed': True, 'interface_changed': False, 'translation_channel_delta': -0.10, 'rotation_channel_delta': 0.10, 'alignment_gap_delta': -0.42, 'shell_entropy_delta': -0.02}]
    v156 = {'highlights': [{'scale': 384, 'seed': 'seed_7', 'case': 'translation_x_neg', 'chart_information_gap_delta': 0.0, 'confidence_delta': 0.0}]}
    rows = fuse_origin_reports(v155, v156)
    assert len(rows) == 1
    assert rows[0].classification == 'representation_rewrite_dominant'
    assert rows[0].severity_score > 0.5


def test_summary_counts_rows() -> None:
    v155 = [
        {'scale': '55', 'seed': 'seed_7', 'case': 'translation_x_pos', 'origin_shift_norm': 0.008, 'process_changed': False, 'readout_changed': False, 'interface_changed': False, 'translation_channel_delta': -0.07, 'rotation_channel_delta': 0.05, 'alignment_gap_delta': -0.08, 'shell_entropy_delta': 0.0},
        {'scale': '55', 'seed': 'seed_8', 'case': 'translation_x_neg', 'origin_shift_norm': 0.014, 'process_changed': True, 'readout_changed': True, 'interface_changed': False, 'translation_channel_delta': -0.08, 'rotation_channel_delta': 0.09, 'alignment_gap_delta': -0.16, 'shell_entropy_delta': 0.0},
    ]
    v156 = {'highlights': [
        {'scale': 55, 'seed': 'seed_7', 'case': 'translation_x_pos', 'chart_information_gap_delta': 0.0, 'confidence_delta': 0.0},
        {'scale': 55, 'seed': 'seed_8', 'case': 'translation_x_neg', 'chart_information_gap_delta': 0.0, 'confidence_delta': 0.0},
    ]}
    rows = fuse_origin_reports(v155, v156)
    summary = summarize_origin_aware_audit(rows)
    assert summary['num_rows'] == 2
    assert summary['classification_counts']['representation_rewrite_dominant'] == 2
