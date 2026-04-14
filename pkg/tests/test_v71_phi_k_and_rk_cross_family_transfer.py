from __future__ import annotations

from analyze_v71_phi_k_and_rk_cross_family_transfer import (
    evaluate_target,
    profile_phase,
    summarize_rows,
    transform_samples,
)


CANDIDATE = {
    'gate_keys': ['g1', 'g2'],
    'nontranslation_key': 'n',
    'sign_key': 's',
}


def make_sample(seed: int, case_name: str, label: str, profile: str, features: dict[str, float]):
    return {
        'scale': 384,
        'seed': seed,
        'case_name': case_name,
        'label': label,
        'profile': profile,
        'phase': profile_phase(profile),
        'features': features,
    }


def toy_source_samples():
    return [
        make_sample(1, 'baseline', 'baseline', 'baseline', {'g1': 0.0, 'g2': 1.0, 'n': -2.0, 's': 0.0}),
        make_sample(2, 'baseline', 'baseline', 'baseline', {'g1': 0.1, 'g2': 1.1, 'n': -1.9, 's': 0.0}),
        make_sample(1, 'rotation_z_pos_early_sharp', 'rotation_z_pos', 'early_sharp', {'g1': 0.0, 'g2': 1.2, 'n': 2.0, 's': 0.0}),
        make_sample(2, 'rotation_z_pos_early_sharp', 'rotation_z_pos', 'early_sharp', {'g1': 0.1, 'g2': 1.3, 'n': 2.1, 's': 0.0}),
        make_sample(1, 'translation_x_neg_mid_balanced', 'translation_x_neg', 'mid_balanced', {'g1': -2.0, 'g2': 0.0, 'n': 0.0, 's': -2.0}),
        make_sample(2, 'translation_x_neg_mid_balanced', 'translation_x_neg', 'mid_balanced', {'g1': -2.1, 'g2': 0.1, 'n': 0.0, 's': -1.9}),
        make_sample(1, 'translation_x_pos_late_soft', 'translation_x_pos', 'late_soft', {'g1': 2.0, 'g2': 0.0, 'n': 0.0, 's': 2.0}),
        make_sample(2, 'translation_x_pos_late_soft', 'translation_x_pos', 'late_soft', {'g1': 2.1, 'g2': 0.1, 'n': 0.0, 's': 1.9}),
    ]


def toy_target_samples():
    return [
        make_sample(3, 'translation_x_pos_early_balanced', 'translation_x_pos', 'early_balanced', {'g1': 3.4, 'g2': 0.0, 'n': 0.0, 's': 2.2}),
        make_sample(4, 'rotation_z_pos_mid_soft', 'rotation_z_pos', 'mid_soft', {'g1': 0.0, 'g2': 1.25, 'n': 1.95, 's': 0.0}),
        make_sample(5, 'baseline', 'baseline', 'baseline', {'g1': 2.7, 'g2': 0.0, 'n': 0.0, 's': 2.1}),
    ]


def test_profile_phase_mapping():
    assert profile_phase('early_sharp') == 'early'
    assert profile_phase('mid_balanced') == 'mid'
    assert profile_phase('late_soft') == 'late'
    assert profile_phase('baseline') == 'baseline'


def test_k1_phase_slot_transfer_runs_across_family_profiles():
    source = toy_source_samples()
    target = toy_target_samples()[:2]
    z_source, z_target, meta = transform_samples(source, target, CANDIDATE, 'k1_profile_centered')
    assert len(z_source) == len(source)
    assert len(z_target) == len(target)
    assert meta['offsets'] is not None
    assert sorted(meta['offsets']['phase_slot_offsets'].keys()) == ['baseline', 'early', 'late', 'mid']


def test_residual_accounting_distinguishes_support_exit_from_semantic_miss():
    source = toy_source_samples()
    target = toy_target_samples()
    _, z_target, meta = transform_samples(source, target, CANDIDATE, 'k0_raw_standardized')
    rows = evaluate_target(z_target, CANDIDATE, meta)
    summary = summarize_rows(rows)

    assert summary['accuracy'] < 1.0  # one semantic miss is intentionally present
    assert summary['support_exit_ratio'] > 0.0  # one correct-but-outside-support case is intentionally present
    assert summary['residual_ratio'] > summary['semantic_error_ratio']
    assert any(r['residual_kind'] == 'support_exit' for r in rows)
    assert any(r['residual_kind'] == 'semantic_miss' for r in rows)
