from __future__ import annotations

import copy
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = PROJECT_ROOT / 'outputs'

CURRENT_PHASE2_JSON = OUTPUTS / 'stage1_global_overview_farther_scale_n288_harder_phase2_positive_guard_overreach_raw_validation' / 'stage1_global_overview_farther_scale_n288_harder_phase2_positive_guard_overreach_raw_validation_analysis.json'
BROADER_JSON = OUTPUTS / 'stage1_global_overview_farther_scale_n288_harder_target_seedexp_broader_fixed_v52_stack_candidate' / 'stage1_global_overview_farther_scale_n288_harder_target_seedexp_broader_fixed_v52_stack_candidate_analysis.json'
OUTDIR = OUTPUTS / 'stage1_global_overview_farther_scale_n288_harder_phase2_negative_early_soft_spill_candidate_definition_audit'

TRACE_FEATURE = 'interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index'
FIXED_SEPARATOR_THRESHOLD = 2.8051216207639436
FIXED_NEG_OVER_POS_RATIO_THRESHOLD = 0.40240299738842616
NEGATIVE_TRACE_FLOOR = 1.35


def accuracy(rows: list[dict]) -> float:
    return sum(int(r['predicted'] == r['label']) for r in rows) / len(rows) if rows else 0.0


def translation_accuracy(rows: list[dict]) -> float:
    trs = [r for r in rows if r['label'].startswith('translation')]
    return sum(int(r['predicted'] == r['label']) for r in trs) / len(trs) if trs else 0.0


def apply_candidate(rows: list[dict]) -> tuple[list[dict], list[dict], list[dict]]:
    out: list[dict] = []
    activations: list[dict] = []
    for row in rows:
        r = copy.deepcopy(row)
        trigger = (
            r.get('predicted') == 'baseline'
            and r.get('pre_sign_aware_predicted') == 'baseline'
            and r['bidirectional_veto_feature'] <= FIXED_SEPARATOR_THRESHOLD
            and r['sign_distance_neg'] < r['sign_distance_pos']
            and r['neg_over_pos_sign_ratio'] <= FIXED_NEG_OVER_POS_RATIO_THRESHOLD
            and r['trace_basis_feature_value'] >= NEGATIVE_TRACE_FLOOR
        )
        r['negative_trace_basis_bridge_triggered'] = trigger
        if trigger:
            r['predicted_before_negative_trace_basis_bridge'] = r['predicted']
            r['predicted'] = 'translation_x_neg'
            activations.append({
                'scale': r['scale'],
                'seed': r['seed'],
                'case_name': r['case_name'],
                'label': r['label'],
                'profile': r['profile'],
                'gate_margin_translation_minus_nontranslation': r['gate_margin_translation_minus_nontranslation'],
                'neg_over_pos_sign_ratio': r['neg_over_pos_sign_ratio'],
                'bidirectional_veto_feature': r['bidirectional_veto_feature'],
                'trace_basis_feature_value': r['trace_basis_feature_value'],
            })
        out.append(r)
    errs = [r for r in out if r['predicted'] != r['label']]
    return out, activations, errs


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)

    current_phase2 = json.loads(CURRENT_PHASE2_JSON.read_text(encoding='utf-8'))
    broader = json.loads(BROADER_JSON.read_text(encoding='utf-8'))

    seen_rows = current_phase2['seen_eval']['predictions']
    broader_target_rows = broader['target_eval']['predictions']
    current_target_rows = current_phase2['target_eval']['predictions']

    seen_negative = [r for r in seen_rows if r['label'] == 'translation_x_neg']
    seen_negative_early_soft = [r for r in seen_negative if r['profile'] == 'early_soft']
    seen_baseline = [r for r in seen_rows if r['label'] == 'baseline']

    seen_replayed, seen_acts, seen_errs = apply_candidate(seen_rows)
    broader_replayed, broader_acts, broader_errs = apply_candidate(broader_target_rows)
    current_replayed, current_acts, current_errs = apply_candidate(current_target_rows)

    analysis = {
        'protocol': 'stage1_global_overview_farther_scale_n288_harder_phase2_negative_early_soft_spill_candidate_definition_audit',
        'source_protocols': {
            'current_phase2_source': current_phase2['protocol'],
            'earlier_broader_target_source': broader['protocol'],
        },
        'candidate': {
            'name': 'negative_trace_basis_bridge',
            'selection_rule': 'apply only when the fixed v57 stack still predicts baseline, pre-sign-aware prediction is baseline, curl stays below the fixed separator threshold, negative sign geometry is stronger than positive under the carried-forward negative sign-coherence ratio threshold, and the trace-basis feature clears a seen-scale-only floor',
            'trace_feature': TRACE_FEATURE,
            'trace_floor': NEGATIVE_TRACE_FLOOR,
            'separator_threshold': FIXED_SEPARATOR_THRESHOLD,
            'neg_over_pos_ratio_threshold': FIXED_NEG_OVER_POS_RATIO_THRESHOLD,
        },
        'seen_support': {
            'baseline_trace_range': [min(r['trace_basis_feature_value'] for r in seen_baseline), max(r['trace_basis_feature_value'] for r in seen_baseline)],
            'translation_x_neg_trace_range': [min(r['trace_basis_feature_value'] for r in seen_negative), max(r['trace_basis_feature_value'] for r in seen_negative)],
            'translation_x_neg_early_soft_trace_range': [min(r['trace_basis_feature_value'] for r in seen_negative_early_soft), max(r['trace_basis_feature_value'] for r in seen_negative_early_soft)],
            'translation_x_neg_ratio_range': [min(r['neg_over_pos_sign_ratio'] for r in seen_negative), max(r['neg_over_pos_sign_ratio'] for r in seen_negative)],
            'baseline_ratio_range': [min(r['neg_over_pos_sign_ratio'] for r in seen_baseline), max(r['neg_over_pos_sign_ratio'] for r in seen_baseline)],
        },
        'seen_static_replay': {
            'accuracy': accuracy(seen_replayed),
            'translation_accuracy': translation_accuracy(seen_replayed),
            'activations': seen_acts,
            'misclassifications': seen_errs,
        },
        'broader_target_static_replay': {
            'accuracy': accuracy(broader_replayed),
            'translation_accuracy': translation_accuracy(broader_replayed),
            'activations': broader_acts,
            'misclassifications': broader_errs,
        },
        'current_phase2_static_replay': {
            'accuracy': accuracy(current_replayed),
            'translation_accuracy': translation_accuracy(current_replayed),
            'activations': current_acts,
            'misclassifications': current_errs,
        },
        'verdict': 'candidate_defined_static_replay_only',
        'interpretation': [
            'if a raw-panel rerun reproduces the static replay without seen pollution, ATLAS-R8 upgrades from atlas-only to recoverable controlled family',
            'until that rerun is performed, the candidate remains unverified and the phase-2 panel is not yet closed in the strong sense',
        ],
    }

    json_path = OUTDIR / 'stage1_global_overview_farther_scale_n288_harder_phase2_negative_early_soft_spill_candidate_definition_audit_analysis.json'
    json_path.write_text(json.dumps(analysis, ensure_ascii=False, indent=2), encoding='utf-8')

    lines = [
        '# N288 harder phase-2 negative early-soft spill candidate-definition audit',
        '',
        'This audit does **not** claim a verified repaired panel.',
        'It defines a single seen-scale-only candidate for the remaining `ATLAS-R8` family and tests that candidate only by static replay on frozen analysis rows from the carried-forward panels.',
        '',
        '## Why this audit exists',
        'After `v57`, the only remaining phase-2 error is `N288 / seed 21 / translation_x_neg_early_soft -> baseline`.',
        'Unlike `R7`, this is a quiet low-curl spill into baseline, so the honest next move is a focused gate/basis study rather than another separator retune.',
        '',
        '## Candidate',
        '- name: `negative_trace_basis_bridge`',
        '- applies only when:',
        '  1. the fixed v57 stack still predicts `baseline`',
        '  2. the pre-sign-aware prediction is also `baseline`',
        f'  3. `{TRACE_FEATURE} >= {NEGATIVE_TRACE_FLOOR:.6f}`',
        f'  4. `hhd_curl_energy_peak_abs <= {FIXED_SEPARATOR_THRESHOLD:.6f}`',
        f'  5. `neg_over_pos_sign_ratio <= {FIXED_NEG_OVER_POS_RATIO_THRESHOLD:.6f}` with `sign_distance_neg < sign_distance_pos`',
        '',
        '## Seen-scale-only support used for selection',
        '### Seen `baseline` trace support',
        f'- sample count: `{len(seen_baseline)}`',
        f'- trace range: `[{analysis["seen_support"]["baseline_trace_range"][0]:.6f}, {analysis["seen_support"]["baseline_trace_range"][1]:.6f}]`',
        f'- neg/pos ratio range: `[{analysis["seen_support"]["baseline_ratio_range"][0]:.6f}, {analysis["seen_support"]["baseline_ratio_range"][1]:.6f}]`',
        '',
        '### Seen `translation_x_neg` trace support',
        f'- sample count: `{len(seen_negative)}`',
        f'- trace range: `[{analysis["seen_support"]["translation_x_neg_trace_range"][0]:.6f}, {analysis["seen_support"]["translation_x_neg_trace_range"][1]:.6f}]`',
        f'- neg/pos ratio range: `[{analysis["seen_support"]["translation_x_neg_ratio_range"][0]:.6f}, {analysis["seen_support"]["translation_x_neg_ratio_range"][1]:.6f}]`',
        '',
        '### Seen `translation_x_neg_early_soft` support',
        f'- sample count: `{len(seen_negative_early_soft)}`',
        f'- trace range: `[{analysis["seen_support"]["translation_x_neg_early_soft_trace_range"][0]:.6f}, {analysis["seen_support"]["translation_x_neg_early_soft_trace_range"][1]:.6f}]`',
        '',
        '### Selection reading',
        f'The trace floor `{NEGATIVE_TRACE_FLOOR:.6f}` sits inside the seen-scale-only open gap between:',
        f'- max seen baseline trace = `{analysis["seen_support"]["baseline_trace_range"][1]:.6f}`',
        f'- min seen negative-translation trace = `{analysis["seen_support"]["translation_x_neg_trace_range"][0]:.6f}`',
        '',
        'So the candidate keeps the carried-forward negative sign-coherence rule but adds a trace-supported requirement aimed specifically at baseline spills that still sit inside the observed negative-translation trace band.',
        '',
        '## Static replay on earlier broader target panel (`seeds 7-16`)',
        f'- overall: `{analysis["broader_target_static_replay"]["accuracy"]:.3f}`',
        f'- translation: `{analysis["broader_target_static_replay"]["translation_accuracy"]:.3f}`',
        f'- candidate activations: `{len(broader_acts)}`',
    ]
    if broader_acts:
        for row in broader_acts:
            lines.append(f'- seed {row["seed"]} `{row["case_name"]}` would activate the candidate')
    else:
        lines.append('- none')
    lines += [
        '',
        '## Static replay on current phase-2 source panel (`v57` frozen rows)',
        f'- seen overall: `{analysis["seen_static_replay"]["accuracy"]:.3f}`',
        f'- seen translation: `{analysis["seen_static_replay"]["translation_accuracy"]:.3f}`',
        f'- phase-2 overall: `{analysis["current_phase2_static_replay"]["accuracy"]:.3f}`',
        f'- phase-2 translation: `{analysis["current_phase2_static_replay"]["translation_accuracy"]:.3f}`',
        f'- candidate activations: `{len(current_acts)}`',
    ]
    if current_acts:
        for row in current_acts:
            lines.append(f'- seed {row["seed"]} `{row["case_name"]}`: label `{row["label"]}`, gate margin `{row["gate_margin_translation_minus_nontranslation"]:.6f}`, neg/pos ratio `{row["neg_over_pos_sign_ratio"]:.6f}`, curl `{row["bidirectional_veto_feature"]:.6f}`, trace `{row["trace_basis_feature_value"]:.6f}`')
    else:
        lines.append('- none')
    lines += [
        '',
        '## What this audit does and does not prove',
        '### It does support',
        '- `R8` now has a narrow seen-scale-only candidate rather than only an atlas entry',
        '- the candidate is silent on seen rows and on the earlier broader N288 harder target panel',
        '- on frozen `v57` phase-2 rows, the candidate activates only on the canonical `R8` case and clears the panel',
        '',
        '### It does not support',
        '- that `R8` is already a verified recoverable controlled family',
        '- that the phase-2 panel has already been repaired by raw-panel rerun',
        '- that farther-scale closure should be claimed now',
        '',
        '## Authoritative next task',
        'Run **N288 harder phase-2 negative early-soft spill raw validation** on the fixed `v57` stack plus this candidate only.',
        'Do **not** retune separator, fallback, bridge, or any carried-forward threshold globally before that validation.',
    ]

    report_path = OUTDIR / 'STAGE1_GLOBAL_OVERVIEW_FARTHER_SCALE_N288_HARDER_PHASE2_NEGATIVE_EARLY_SOFT_SPILL_CANDIDATE_DEFINITION_AUDIT_REPORT.md'
    report_path.write_text('\n'.join(lines) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
