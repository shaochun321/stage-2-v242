from __future__ import annotations

import argparse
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

import analyze_stage1_global_overview_farther_scale_n288_harder_phase2_negative_early_soft_spill_raw_validation as phase2

base = phase2.base


def main() -> None:
    ap = argparse.ArgumentParser(description='Consolidated fresh raw replay of the full N288 harder target family (seeds 7-24) under the fixed v59 stack.')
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

    seen_rows, seen_bridge_acts, seen_errs = phase2.apply_negative_trace_basis_bridge(seen_eval_v57['predictions'])
    target_rows, target_bridge_acts, target_errs = phase2.apply_negative_trace_basis_bridge(target_eval_v57['predictions'])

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

    target_seeds = sorted({row['seed'] for row in target_rows})
    payload = {
        'protocol': 'stage1_global_overview_farther_scale_n288_harder_full_target_family_v59_stack_consolidated_raw_replay',
        'source_protocols': {
            'fixed_stack_source': 'stage1_global_overview_farther_scale_n288_harder_phase2_negative_early_soft_spill_raw_validation',
            'earlier_broader_reference': 'stage1_global_overview_farther_scale_n288_harder_target_seedexp_broader_fixed_v52_stack_candidate',
            'phase2_reference': 'stage1_global_overview_farther_scale_n288_harder_target_seedexp_phase2_fixed_v53_stack_candidate',
        },
        'seen_root': args.seen_root,
        'target_root': args.target_root,
        'selection_rule': 'rebuild the full N288 harder target family from source and replay the fixed v59 stack exactly, with no retuning of separator, fallback, bridge, or guard thresholds before evaluation',
        'seen_scales': [64, 96, 128],
        'seen_seeds': [7, 8],
        'target_scale': 288,
        'target_seeds': target_seeds,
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
                'trace_floor': phase2.NEGATIVE_TRACE_FLOOR,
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
        'verdict': 'consolidated_raw_replay',
        'interpretation': [
            'if the full target family stays clean, the N288 harder line can be frozen as controlled farther-scale recoverability under the fixed v59 stack',
            'if earlier broader seeds re-open errors, v59 remains only a phase-2 closure and the line should not be frozen',
        ],
    }
    json_path = outdir / 'stage1_global_overview_farther_scale_n288_harder_full_target_family_v59_stack_consolidated_raw_replay_analysis.json'
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')

    errs = payload['target_misclassifications']
    lines = [
        '# Stage-1 farther-scale N288 harder full target family v59-stack consolidated raw replay',
        '',
        'This protocol rebuilds the full earlier-plus-phase2 N288 harder target family from source and replays the fixed v59 stack with no retuning.',
        '',
        '## Fixed v59 stack',
        f'- separator: `{base.BIDIRECTIONAL_VETO_KEY} > {base.FIXED_SEPARATOR_THRESHOLD:.6f}`',
        f'- negative fallback: `neg_over_pos <= {base.FIXED_NEG_OVER_POS_RATIO_THRESHOLD:.6f}` and `gate_margin <= {base.FIXED_NEG_GATE_MARGIN_THRESHOLD:.6f}` when nontranslation baseline-like',
        f'- negative translation-margin guard: `gate_margin_translation_minus_nontranslation <= {base.TRANSLATION_MARGIN_GUARD_THRESHOLD:.6f}` when pre-veto is `translation_x_neg`',
        f'- positive trace-basis bridge: `{base.POSITIVE_TRACE_FEATURE} >= {base.POSITIVE_TRACE_THRESHOLD:.6f}`',
        f'- baseline-support guard: `{base.POSITIVE_TRACE_FEATURE} <= {base.BASELINE_SUPPORT_THRESHOLD:.6f}` when current prediction is `translation_x_pos`',
        f'- positive translation-margin guard: `gate_margin_translation_minus_nontranslation <= {base.POSITIVE_TRANSLATION_MARGIN_GUARD_THRESHOLD:.6f}` when pre-veto is `translation_x_pos`',
        f'- negative guard overreach restore: restore separator when the negative translation-margin guard would trigger but `{base.BIDIRECTIONAL_VETO_KEY} > {base.NEGATIVE_GUARD_CURL_CEILING:.6f}`',
        f'- positive guard overreach restore: restore separator when the positive translation-margin guard would trigger but `{base.BIDIRECTIONAL_VETO_KEY} > {base.POSITIVE_GUARD_RESTORE_CURL_FLOOR:.6f}`',
        f'- negative trace-basis bridge: when the fixed v57 stack still predicts `baseline`, pre-sign-aware prediction is also `baseline`, `{base.BIDIRECTIONAL_VETO_KEY} <= {base.FIXED_SEPARATOR_THRESHOLD:.6f}`, `neg_over_pos <= {base.FIXED_NEG_OVER_POS_RATIO_THRESHOLD:.6f}` with `sign_distance_neg < sign_distance_pos`, and `{base.POSITIVE_TRACE_FEATURE} >= {phase2.NEGATIVE_TRACE_FLOOR:.6f}`, restore to `translation_x_neg`',
        '',
        '## Results',
        f'- seen overall: `{seen_eval["accuracy"]:.3f}`',
        f'- seen translation: `{seen_eval["translation_accuracy"]:.3f}`',
        f'- N288 overall: `{target_eval["accuracy"]:.3f}`',
        f'- N288 translation: `{target_eval["translation_accuracy"]:.3f}`',
        f'- target seeds: `{target_seeds[0]}-{target_seeds[-1]}` ({len(target_seeds)} seeds)',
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
        '- this is the first full earlier-plus-phase2 raw replay under the frozen v59 stack',
        '- a clean result means the earlier broader seeds do not reopen the line after the ATLAS-R8 bridge is added',
        '- even a clean replay still supports only controlled recoverability, not unrestricted scale closure or direct symbolic emission from the body',
    ]
    report_path = outdir / 'STAGE1_GLOBAL_OVERVIEW_FARTHER_SCALE_N288_HARDER_FULL_TARGET_FAMILY_V59_STACK_CONSOLIDATED_RAW_REPLAY_REPORT.md'
    report_path.write_text('\n'.join(lines) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
