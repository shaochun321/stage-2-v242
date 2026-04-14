from __future__ import annotations

import argparse
import copy
import json
import os
import sys
from pathlib import Path

THIS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = THIS_DIR.parent
os.environ.setdefault('MPLCONFIGDIR', str(PROJECT_ROOT / '.mplconfig'))
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
if str(THIS_DIR) not in sys.path:
    sys.path.insert(0, str(THIS_DIR))
SRC_DIR = PROJECT_ROOT / 'src'
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import analyze_stage1_global_overview_farther_scale_n288_harder_phase2_positive_guard_overreach_raw_validation as base

NEGATIVE_TRACE_FLOOR = 1.35
CANDIDATE_NAME = 'negative_trace_basis_bridge'


def apply_negative_trace_basis_bridge(rows: list[dict]) -> tuple[list[dict], list[dict], list[dict]]:
    out: list[dict] = []
    activations: list[dict] = []
    for row in rows:
        r = copy.deepcopy(row)
        trigger = (
            r.get('predicted') == 'baseline'
            and r.get('pre_sign_aware_predicted') == 'baseline'
            and r['bidirectional_veto_feature'] <= base.FIXED_SEPARATOR_THRESHOLD
            and r['sign_distance_neg'] < r['sign_distance_pos']
            and r['neg_over_pos_sign_ratio'] <= base.FIXED_NEG_OVER_POS_RATIO_THRESHOLD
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
    ap = argparse.ArgumentParser(description='Raw validation of the phase-2 negative early-soft spill bridge on N288 harder target seeds 17-24.')
    ap.add_argument('--seen-root', required=True)
    ap.add_argument('--target-root', required=True)
    ap.add_argument('--outdir', required=True)
    args = ap.parse_args()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    seen = base.load_panel(Path(args.seen_root))
    target = base.load_panel(Path(args.target_root))

    feat_keys = sorted(set(base.GATE_KEYS + base.NONTRANSLATION_KEYS + base.SIGN_KEYS))
    means, stds = base.zscore_fit(seen, feat_keys)
    seen_z = base.zscore_apply(seen, means, stds)
    target_z = base.zscore_apply(target, means, stds)

    t_center = base.class_mean(seen_z, lambda s: s['label'].startswith('translation'), base.GATE_KEYS)
    nt_center = base.class_mean(seen_z, lambda s: not s['label'].startswith('translation'), base.GATE_KEYS)
    b_center = base.class_mean(seen_z, lambda s: s['label'] == 'baseline', base.NONTRANSLATION_KEYS)
    r_center = base.class_mean(seen_z, lambda s: s['label'] == 'rotation_z_pos', base.NONTRANSLATION_KEYS)
    pos_center = base.class_mean(seen_z, lambda s: s['label'] == 'translation_x_pos', base.SIGN_KEYS)
    neg_center = base.class_mean(seen_z, lambda s: s['label'] == 'translation_x_neg', base.SIGN_KEYS)

    seen_eval_v57, seen_acts = base.eval_dataset(seen_z, t_center, nt_center, b_center, r_center, pos_center, neg_center)
    target_eval_v57, target_acts = base.eval_dataset(target_z, t_center, nt_center, b_center, r_center, pos_center, neg_center)

    seen_rows, seen_bridge_acts, seen_errs = apply_negative_trace_basis_bridge(seen_eval_v57['predictions'])
    target_rows, target_bridge_acts, target_errs = apply_negative_trace_basis_bridge(target_eval_v57['predictions'])

    seen_eval = {
        'accuracy': base.accuracy(seen_rows),
        'translation_accuracy': base.translation_accuracy(seen_rows),
        'predictions': seen_rows,
    }
    target_eval = {
        'accuracy': base.accuracy(target_rows),
        'translation_accuracy': base.translation_accuracy(target_rows),
        'predictions': target_rows,
    }

    payload = {
        'protocol': 'stage1_global_overview_farther_scale_n288_harder_phase2_negative_early_soft_spill_raw_validation',
        'source_protocols': {
            'candidate_definition_audit': 'stage1_global_overview_farther_scale_n288_harder_phase2_negative_early_soft_spill_candidate_definition_audit',
            'phase2_positive_guard_raw_validation': 'stage1_global_overview_farther_scale_n288_harder_phase2_positive_guard_overreach_raw_validation',
            'phase2_seedexp_source': 'stage1_global_overview_farther_scale_n288_harder_target_seedexp_phase2_fixed_v53_stack_candidate',
        },
        'seen_root': args.seen_root,
        'target_root': args.target_root,
        'selection_rule': 'carry forward the fixed v57 stack and add the negative_trace_basis_bridge candidate exactly as defined in v58; no threshold was changed after candidate definition',
        'seen_scales': [64, 96, 128],
        'seen_seeds': [7, 8],
        'target_scale': 288,
        'target_seeds': [17, 18, 19, 20, 21, 22, 23, 24],
        'profiles': list(base.PROFILES),
        'fixed_stack': {
            'separator': {'feature': base.BIDIRECTIONAL_VETO_KEY, 'threshold': base.FIXED_SEPARATOR_THRESHOLD},
            'negative_fallback': {'neg_over_pos_ratio_threshold': base.FIXED_NEG_OVER_POS_RATIO_THRESHOLD, 'gate_margin_threshold': base.FIXED_NEG_GATE_MARGIN_THRESHOLD},
            'translation_margin_guard': {'threshold': base.TRANSLATION_MARGIN_GUARD_THRESHOLD},
            'positive_trace_bridge': {'feature': base.POSITIVE_TRACE_FEATURE, 'threshold': base.POSITIVE_TRACE_THRESHOLD, 'direction': base.POSITIVE_TRACE_DIRECTION},
            'baseline_support_guard': {'threshold': base.BASELINE_SUPPORT_THRESHOLD},
            'positive_translation_margin_guard': {'threshold': base.POSITIVE_TRANSLATION_MARGIN_GUARD_THRESHOLD},
            'negative_guard_overreach_restore': {'curl_ceiling': base.NEGATIVE_GUARD_CURL_CEILING},
            'positive_guard_overreach_restore': {'curl_floor': base.POSITIVE_GUARD_RESTORE_CURL_FLOOR},
            'negative_trace_basis_bridge': {
                'trace_feature': base.POSITIVE_TRACE_FEATURE,
                'trace_floor': NEGATIVE_TRACE_FLOOR,
                'separator_threshold': base.FIXED_SEPARATOR_THRESHOLD,
                'neg_over_pos_ratio_threshold': base.FIXED_NEG_OVER_POS_RATIO_THRESHOLD,
            },
        },
        'seen_eval_before_bridge': seen_eval_v57,
        'target_eval_before_bridge': target_eval_v57,
        'seen_eval': seen_eval,
        'target_eval': target_eval,
        'seen_trigger_counts': {**{k: len(v) for k, v in seen_acts.items()}, 'negative_trace_basis_bridge_triggered': len(seen_bridge_acts)},
        'target_trigger_counts': {**{k: len(v) for k, v in target_acts.items()}, 'negative_trace_basis_bridge_triggered': len(target_bridge_acts)},
        'seen_negative_trace_basis_bridge_triggered': seen_bridge_acts,
        'target_negative_trace_basis_bridge_triggered': target_bridge_acts,
        'seen_misclassifications': seen_errs,
        'target_misclassifications': target_errs,
        'verdict': 'raw_validation',
        'interpretation': [
            'if the target panel clears without seen pollution, ATLAS-R8 upgrades from candidate-defined to recoverable controlled family',
            'if residuals remain, the bridge was too weak or mislocalized and the family remains unresolved',
        ],
    }

    json_path = outdir / 'stage1_global_overview_farther_scale_n288_harder_phase2_negative_early_soft_spill_raw_validation_analysis.json'
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')

    errs = payload['target_misclassifications']
    lines = [
        '# Stage-1 farther-scale N288 harder phase-2 negative early-soft spill raw validation',
        '',
        'This protocol performs a raw-panel validation of the phase-2 negative early-soft spill bridge defined in v58. The fixed carried-forward v57 stack is unchanged except for adding the candidate exactly as defined there.',
        '',
        '## Fixed carried-forward stack + candidate',
        f'- separator: `{base.BIDIRECTIONAL_VETO_KEY} > {base.FIXED_SEPARATOR_THRESHOLD:.6f}`',
        f'- negative fallback: `neg_over_pos <= {base.FIXED_NEG_OVER_POS_RATIO_THRESHOLD:.6f}` and `gate_margin <= {base.FIXED_NEG_GATE_MARGIN_THRESHOLD:.6f}` when nontranslation baseline-like',
        f'- negative translation-margin guard: `gate_margin_translation_minus_nontranslation <= {base.TRANSLATION_MARGIN_GUARD_THRESHOLD:.6f}` when pre-veto is `translation_x_neg`',
        f'- positive trace-basis bridge: `{base.POSITIVE_TRACE_FEATURE} >= {base.POSITIVE_TRACE_THRESHOLD:.6f}`',
        f'- baseline-support guard: `{base.POSITIVE_TRACE_FEATURE} <= {base.BASELINE_SUPPORT_THRESHOLD:.6f}` when current prediction is `translation_x_pos`',
        f'- positive translation-margin guard: `gate_margin_translation_minus_nontranslation <= {base.POSITIVE_TRANSLATION_MARGIN_GUARD_THRESHOLD:.6f}` when pre-veto is `translation_x_pos`',
        f'- negative guard overreach restore: restore separator when the negative translation-margin guard would trigger but `{base.BIDIRECTIONAL_VETO_KEY} > {base.NEGATIVE_GUARD_CURL_CEILING:.6f}`',
        f'- positive guard overreach restore: restore separator when the positive translation-margin guard would trigger but `{base.BIDIRECTIONAL_VETO_KEY} > {base.POSITIVE_GUARD_RESTORE_CURL_FLOOR:.6f}`',
        f'- negative trace-basis bridge: when the fixed v57 stack still predicts `baseline`, pre-sign-aware prediction is also `baseline`, `{base.BIDIRECTIONAL_VETO_KEY} <= {base.FIXED_SEPARATOR_THRESHOLD:.6f}`, `neg_over_pos <= {base.FIXED_NEG_OVER_POS_RATIO_THRESHOLD:.6f}` with `sign_distance_neg < sign_distance_pos`, and `{base.POSITIVE_TRACE_FEATURE} >= {NEGATIVE_TRACE_FLOOR:.6f}`, restore to `translation_x_neg`',
        '',
        '## Results',
        f'- seen overall: `{seen_eval["accuracy"]:.3f}`',
        f'- seen translation: `{seen_eval["translation_accuracy"]:.3f}`',
        f'- N288 overall: `{target_eval["accuracy"]:.3f}`',
        f'- N288 translation: `{target_eval["translation_accuracy"]:.3f}`',
        '',
        '## Trigger counts (target)',
        f'- negative translation-margin guard: `{len(target_acts["translation_margin_guard_triggered"])} `',
        f'- negative guard overreach restore: `{len(target_acts["negative_guard_overreach_restore_triggered"])} `',
        f'- negative fallback: `{len(target_acts["negative_sign_aware_fallback_triggered"])} `',
        f'- positive trace bridge: `{len(target_acts["positive_trace_basis_bridge_triggered"])} `',
        f'- baseline-support guard: `{len(target_acts["baseline_support_guard_triggered"])} `',
        f'- positive translation-margin guard: `{len(target_acts["positive_translation_margin_guard_triggered"])} `',
        f'- positive guard overreach restore: `{len(target_acts["positive_guard_overreach_restore_triggered"])} `',
        f'- negative trace-basis bridge: `{len(target_bridge_acts)} `',
        '',
        '## Negative trace-basis bridge activations (target)',
    ]
    if target_bridge_acts:
        for row in target_bridge_acts:
            lines.append(
                f'- seed {row["seed"]} `{row["case_name"]}`: label `{row["label"]}`, gate margin `{row["gate_margin_translation_minus_nontranslation"]:.6f}`, neg/pos ratio `{row["neg_over_pos_sign_ratio"]:.6f}`, curl `{row["bidirectional_veto_feature"]:.6f}`, trace `{row["trace_basis_feature_value"]:.6f}`'
            )
    else:
        lines.append('- none')
    lines += [
        '',
        '## Remaining target errors',
    ]
    if errs:
        for row in errs:
            lines.append(f'- seed {row["seed"]} `{row["case_name"]}`: `{row["label"]}` -> `{row["predicted"]}`')
    else:
        lines.append('- none')
    lines += [
        '',
        '## Interpretation',
        '- this result is about ATLAS-R8 raw validation on the phase-2 target-seed panel',
        '- if seen scales remain clean and the target panel clears, the family upgrades from candidate-defined to recoverable controlled family',
        '- this still does not justify narrating unrestricted all-scale closure or conflating the bridge with proof that compensation is unnecessary',
    ]
    report_path = outdir / 'STAGE1_GLOBAL_OVERVIEW_FARTHER_SCALE_N288_HARDER_PHASE2_NEGATIVE_EARLY_SOFT_SPILL_RAW_VALIDATION_REPORT.md'
    report_path.write_text('\n'.join(lines) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
