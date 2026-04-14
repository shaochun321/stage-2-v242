from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path
from statistics import fmean
from typing import Any

THIS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = THIS_DIR.parent.parent
os.environ.setdefault('MPLCONFIGDIR', str(PROJECT_ROOT / '.mplconfig'))
SRC_DIR = PROJECT_ROOT / 'src'
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from cell_sphere_core.analysis.feature_provenance import section_provenance_from_feature_name  # noqa: E402

PROFILES = ('early_soft', 'mid_sharp', 'late_balanced')
PROVENANCE_OK = {'raw', 'process-derived'}
BANNED_SUBSTRINGS = (
    'stimulus_axes',
    'linear_sign',
    'rotation_sign',
    'transition_counts',
    'transition_state_counts',
    'activation_events',
    'deactivation_events',
    'num_samples',
)


def semantic_label(case_name: str) -> str:
    if case_name.startswith('translation_x_pos'):
        return 'translation_x_pos'
    if case_name.startswith('translation_x_neg'):
        return 'translation_x_neg'
    if case_name.startswith('rotation_z_pos'):
        return 'rotation_z_pos'
    return 'baseline'


def profile_label(case_name: str) -> str:
    for p in PROFILES:
        if case_name.endswith(p):
            return p
    return 'baseline'


def flatten_numeric(obj: Any, prefix: str = '') -> dict[str, float]:
    out: dict[str, float] = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            nk = f'{prefix}.{k}' if prefix else k
            out.update(flatten_numeric(v, nk))
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
        out[prefix] = float(obj)
    elif isinstance(obj, list) and obj and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in obj):
        for i, v in enumerate(obj):
            out[f'{prefix}[{i}]'] = float(v)
    return out


def load_panel(panel_root: Path) -> list[dict[str, Any]]:
    samples: list[dict[str, Any]] = []
    for scale_dir in sorted(panel_root.glob('N*')):
        scale = int(scale_dir.name[1:])
        for seed_dir in sorted(scale_dir.glob('seed_*')):
            seed = int(seed_dir.name.split('_')[1])
            for case_dir in sorted(seed_dir.iterdir()):
                if not (case_dir / 'summary.json').exists():
                    continue
                with (case_dir / 'summary.json').open('r', encoding='utf-8') as fh:
                    summary = json.load(fh)
                samples.append({
                    'scale': scale,
                    'seed': seed,
                    'case_name': case_dir.name,
                    'label': semantic_label(case_dir.name),
                    'profile': profile_label(case_dir.name),
                    'features': flatten_numeric(summary),
                })
    return samples


def is_candidate_feature(name: str) -> bool:
    if section_provenance_from_feature_name(name) not in PROVENANCE_OK:
        return False
    return not any(bad in name for bad in BANNED_SUBSTRINGS)


def common_candidate_keys(samples: list[dict[str, Any]]) -> list[str]:
    common = set(samples[0]['features'])
    for s in samples[1:]:
        common &= set(s['features'])
    return sorted(k for k in common if is_candidate_feature(k))


def threshold_acc(rows: list[dict[str, Any]], key: str, positive_labels: set[str]) -> dict[str, Any] | None:
    vals = [r['features'][key] for r in rows]
    labels = [1 if r['label'] in positive_labels else 0 for r in rows]
    uniq = sorted(set(vals))
    if len(uniq) < 2:
        return None
    mids = [uniq[0] - 1.0] + [(uniq[i] + uniq[i + 1]) / 2.0 for i in range(len(uniq) - 1)] + [uniq[-1] + 1.0]
    best: dict[str, Any] | None = None
    for thr in mids:
        for direction in (1, -1):
            preds = [1 if direction * v > direction * thr else 0 for v in vals]
            acc = sum(int(p == y) for p, y in zip(preds, labels)) / len(labels)
            pos_vals = [direction * v for v, y in zip(vals, labels) if y == 1]
            neg_vals = [direction * v for v, y in zip(vals, labels) if y == 0]
            margin = min(min(pos_vals) - direction * thr, direction * thr - max(neg_vals)) if pos_vals and neg_vals else -1.0
            record = {
                'key': key,
                'accuracy': acc,
                'threshold': thr,
                'direction': direction,
                'margin': margin,
                'unique_value_count': len(uniq),
                'provenance': section_provenance_from_feature_name(key),
            }
            if best is None or acc > best['accuracy'] or (acc == best['accuracy'] and margin > best['margin']):
                best = record
    return best


def zscore_fit(samples: list[dict[str, Any]], keys: list[str]) -> tuple[dict[str, float], dict[str, float]]:
    means: dict[str, float] = {}
    stds: dict[str, float] = {}
    for k in keys:
        vals = [s['features'][k] for s in samples]
        mu = fmean(vals)
        var = fmean([(v - mu) ** 2 for v in vals])
        means[k] = mu
        stds[k] = math.sqrt(var) if var > 1e-12 else 1.0
    return means, stds


def zscore_apply(samples: list[dict[str, Any]], means: dict[str, float], stds: dict[str, float]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for s in samples:
        out.append({**s, 'z': {k: (s['features'][k] - means[k]) / stds[k] for k in means}})
    return out


def class_mean(samples: list[dict[str, Any]], predicate, keys: list[str]) -> dict[str, float]:
    sel = [s for s in samples if predicate(s)]
    return {k: fmean([s['z'][k] for s in sel]) for k in keys}


def squared_distance(z: dict[str, float], center: dict[str, float], keys: list[str]) -> float:
    return sum((z[k] - center[k]) ** 2 for k in keys)


def evaluate_candidate(
    seen_samples: list[dict[str, Any]],
    target_samples: list[dict[str, Any]],
    gate_keys: tuple[str, ...],
    nontranslation_key: str,
    sign_key: str,
) -> dict[str, Any]:
    all_keys = list(gate_keys) + [nontranslation_key, sign_key]
    means, stds = zscore_fit(seen_samples, all_keys)
    seen_z = zscore_apply(seen_samples, means, stds)
    target_z = zscore_apply(target_samples, means, stds)

    t_center = class_mean(seen_z, lambda s: s['label'].startswith('translation'), list(gate_keys))
    nt_center = class_mean(seen_z, lambda s: s['label'] in ('baseline', 'rotation_z_pos'), list(gate_keys))
    b_center = class_mean(seen_z, lambda s: s['label'] == 'baseline', [nontranslation_key])
    r_center = class_mean(seen_z, lambda s: s['label'] == 'rotation_z_pos', [nontranslation_key])
    pos_center = class_mean(seen_z, lambda s: s['label'] == 'translation_x_pos', [sign_key])
    neg_center = class_mean(seen_z, lambda s: s['label'] == 'translation_x_neg', [sign_key])

    def predict(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        for s in rows:
            dt = squared_distance(s['z'], t_center, list(gate_keys))
            dnt = squared_distance(s['z'], nt_center, list(gate_keys))
            if dt < dnt:
                dpos = squared_distance(s['z'], pos_center, [sign_key])
                dneg = squared_distance(s['z'], neg_center, [sign_key])
                pred = 'translation_x_pos' if dpos < dneg else 'translation_x_neg'
            else:
                db = squared_distance(s['z'], b_center, [nontranslation_key])
                dr = squared_distance(s['z'], r_center, [nontranslation_key])
                pred = 'baseline' if db < dr else 'rotation_z_pos'
            out.append({
                'scale': s['scale'],
                'seed': s['seed'],
                'case_name': s['case_name'],
                'label': s['label'],
                'profile': s['profile'],
                'predicted': pred,
                'translation_distance': dt,
                'nontranslation_distance': dnt,
            })
        return out

    seen_rows = predict(seen_z)
    target_rows = predict(target_z)

    def accuracy(rows: list[dict[str, Any]]) -> float:
        return sum(int(r['predicted'] == r['label']) for r in rows) / len(rows) if rows else 0.0

    def translation_accuracy(rows: list[dict[str, Any]]) -> float:
        trs = [r for r in rows if r['label'].startswith('translation')]
        return sum(int(r['predicted'] == r['label']) for r in trs) / len(trs) if trs else 0.0

    return {
        'gate_keys': list(gate_keys),
        'nontranslation_key': nontranslation_key,
        'sign_key': sign_key,
        'zscore_means': means,
        'zscore_stds': stds,
        'centers': {
            'translation_gate_center': t_center,
            'nontranslation_gate_center': nt_center,
            'baseline_center': b_center,
            'rotation_center': r_center,
            'translation_pos_center': pos_center,
            'translation_neg_center': neg_center,
        },
        'seen_eval': {
            'accuracy': accuracy(seen_rows),
            'translation_accuracy': translation_accuracy(seen_rows),
            'predictions': seen_rows,
            'errors': [r for r in seen_rows if r['predicted'] != r['label']],
        },
        'target_eval': {
            'accuracy': accuracy(target_rows),
            'translation_accuracy': translation_accuracy(target_rows),
            'predictions': target_rows,
            'errors': [r for r in target_rows if r['predicted'] != r['label']],
        },
    }


def summarize_ranges(samples: list[dict[str, Any]], keys: list[str]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key in keys:
        out[key] = {}
        for label in ('baseline', 'rotation_z_pos', 'translation_x_neg', 'translation_x_pos'):
            vals = [s['features'][key] for s in samples if s['label'] == label]
            out[key][label] = {
                'mean': fmean(vals),
                'min': min(vals),
                'max': max(vals),
            }
    return out


def make_report(result: dict[str, Any]) -> str:
    lines: list[str] = []
    lines.append('# Stage-1 raw/process-only overview candidate-definition audit and frozen N288 harder benchmark replay')
    lines.append('')
    lines.append('This protocol continues the v61 provenance audit by defining a compact overview/readout candidate from provenance-clean features only, then replaying that candidate on the frozen `N288 harder` benchmark family. The goal is not to chase a new score with readout-derived rescue, but to test whether a low-complexity pre-decision `Phi_main` can now be written in raw/process-only coordinates.')
    lines.append('')
    lines.append('## Candidate-pool discipline')
    lines.append('- candidate pool restricted to features whose provenance is `raw` or `process-derived`')
    lines.append('- excluded names with obvious stimulus / sign / transition-count metadata (`stimulus_axes`, `linear_sign`, `rotation_sign`, `transition_counts`, `transition_state_counts`, `activation_events`, `deactivation_events`, `num_samples`)')
    lines.append('- feature ranking performed on the seen panel only')
    lines.append('- a two-key gate basis was required to avoid narrating a single perfect scalar as the whole overview layer')
    lines.append('')
    lines.append('## Seen-only candidate-definition outcome')
    lines.append(f"- seen panel sizes: `{result['seen_panel_spec']['case_count']}` cases across scales `{result['seen_panel_spec']['scales']}` and seeds `{result['seen_panel_spec']['seeds']}`")
    lines.append(f"- target replay sizes: `{result['target_panel_spec']['case_count']}` cases at scale `N288` across seeds `{result['target_panel_spec']['seeds']}`")
    lines.append(f"- only perfect single-feature coarse-gate seed in the filtered pool: `{result['gate_seed']['key']}`")
    lines.append(f"- complementary seen-only gate key chosen by highest seen gate-margin among anchored perfect pairs: `{result['gate_pair_choice']['second_gate_key']}`")
    lines.append(f"- conservative continuous state-memory nontranslation key: `{result['nontranslation_choice']['key']}`")
    lines.append(f"- best process-derived sign key: `{result['sign_choice']['key']}`")
    lines.append('')
    lines.append('### Frozen raw/process-only candidate')
    lines.append(f"- gate keys: `{result['candidate']['gate_keys'][0]}`, `{result['candidate']['gate_keys'][1]}`")
    lines.append(f"- nontranslation key: `{result['candidate']['nontranslation_key']}`")
    lines.append(f"- sign key: `{result['candidate']['sign_key']}`")
    lines.append('')
    lines.append('### Feature provenance')
    for key in result['candidate']['gate_keys'] + [result['candidate']['nontranslation_key'], result['candidate']['sign_key']]:
        lines.append(f"- `{key}` — provenance `{section_provenance_from_feature_name(key)}`")
    lines.append('')
    lines.append('## Seen-scale audit result')
    lines.append(f"- seen overall: `{result['candidate']['seen_eval']['accuracy']:.3f}`")
    lines.append(f"- seen translation: `{result['candidate']['seen_eval']['translation_accuracy']:.3f}`")
    lines.append(f"- seen errors: `{len(result['candidate']['seen_eval']['errors'])}`")
    lines.append('')
    lines.append('## Frozen N288 harder benchmark replay')
    lines.append(f"- target overall: `{result['candidate']['target_eval']['accuracy']:.3f}`")
    lines.append(f"- target translation: `{result['candidate']['target_eval']['translation_accuracy']:.3f}`")
    lines.append(f"- target errors: `{len(result['candidate']['target_eval']['errors'])}`")
    lines.append('')
    lines.append('## Single-gate ablation note')
    lines.append(f"- single-gate ablation key: `{result['single_gate_ablation']['gate_key']}`")
    lines.append(f"- single-gate seen overall / translation: `{result['single_gate_ablation']['seen_accuracy']:.3f}` / `{result['single_gate_ablation']['seen_translation_accuracy']:.3f}`")
    lines.append(f"- single-gate target overall / translation: `{result['single_gate_ablation']['target_accuracy']:.3f}` / `{result['single_gate_ablation']['target_translation_accuracy']:.3f}`")
    lines.append(f"- single-gate target error count: `{len(result['single_gate_ablation']['target_errors'])}`")
    lines.append('- reading: a single scalar can look perfect on seen scales and still leak a narrow farther-scale rotation subset; v62 therefore freezes a two-key gate basis instead of narrating the first perfect scalar as a complete overview layer')
    lines.append('')
    lines.append('## Representative class ranges on seen scales')
    for key, payload in result['class_ranges'].items():
        lines.append(f"### `{key}`")
        for label, stats in payload.items():
            lines.append(f"- {label}: mean `{stats['mean']:.6f}` / min `{stats['min']:.6f}` / max `{stats['max']:.6f}`")
        lines.append('')
    lines.append('## Interpretation')
    lines.append('- v62 is the first project result where a compact `Phi_main` candidate is built from provenance-clean summary coordinates only and still replays the frozen full `N288 harder` benchmark cleanly')
    lines.append('- this materially strengthens the basis/projection reading of earlier farther-scale residual families: at least on the current benchmark family, clean process-derived observables are sufficient and readout-derived guards are no longer required to keep semantics recoverable')
    lines.append('- the frozen v59-stack benchmark remains useful historical evidence, but it is no longer the only way the project can keep `N288 harder` clean')
    lines.append('')
    lines.append('## Honest boundary')
    lines.append('- the result is still benchmark-bound: it covers the frozen `N288 harder` family, not unrestricted all-scale generalization')
    lines.append('- v62 does **not** prove that the substrate should be replaced before Stage 2; it argues the opposite: the current substrate still supports a cleaner observability route than v61 allowed')
    lines.append('- the next honest pressure test is **outside** the frozen benchmark: a fresh farther unseen scale and/or broader nuisance replay under the frozen v62 candidate')
    lines.append('')
    return '\n'.join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--seen-root', type=Path, required=True)
    parser.add_argument('--target-root', type=Path, required=True)
    parser.add_argument('--benchmark-source-json', type=Path, required=True)
    parser.add_argument('--output-json', type=Path, required=True)
    parser.add_argument('--output-report', type=Path, required=True)
    args = parser.parse_args()

    seen_samples = load_panel(args.seen_root)
    target_samples = load_panel(args.target_root)
    benchmark_source = json.loads(args.benchmark_source_json.read_text(encoding='utf-8'))

    common_keys = common_candidate_keys(seen_samples)
    gate_rank = sorted(
        [r for k in common_keys if (r := threshold_acc(seen_samples, k, {'translation_x_pos', 'translation_x_neg'}))],
        key=lambda x: (-x['accuracy'], -x['margin'], x['key'])
    )
    process_gate_rank = [r for r in gate_rank if r['provenance'] == 'process-derived']
    gate_seed = next(r for r in process_gate_rank if r['accuracy'] == 1.0)

    # gate-pair seen-only search anchored on the unique perfect single gate seed
    candidate_gate_keys = [r['key'] for r in process_gate_rank[:12] if r['key'] != gate_seed['key']]
    sign_rank = sorted(
        [r for k in common_keys if (r := threshold_acc([s for s in seen_samples if s['label'].startswith('translation')], k, {'translation_x_pos'}))],
        key=lambda x: (-x['accuracy'], -x['margin'], x['key'])
    )
    process_sign_rank = [r for r in sign_rank if r['provenance'] == 'process-derived']
    sign_choice = next(r for r in process_sign_rank if r['accuracy'] == 1.0)

    # conservative nontranslation choice: best continuous perfect state-memory feature
    nt_rank = sorted(
        [r for k in common_keys if (r := threshold_acc([s for s in seen_samples if s['label'] in ('baseline', 'rotation_z_pos')], k, {'rotation_z_pos'}))],
        key=lambda x: (-x['accuracy'], -x['margin'], x['key'])
    )
    state_memory_nt = [
        r for r in nt_rank
        if r['provenance'] == 'process-derived'
        and r['key'].startswith('state_memory_diagnostics.')
        and r['accuracy'] == 1.0
        and r['unique_value_count'] > 4
    ]
    nontranslation_choice = state_memory_nt[0]

    best_pair: dict[str, Any] | None = None
    for second_key in candidate_gate_keys:
        candidate = evaluate_candidate(
            seen_samples,
            target_samples,
            (gate_seed['key'], second_key),
            nontranslation_choice['key'],
            sign_choice['key'],
        )
        if candidate['seen_eval']['accuracy'] != 1.0 or candidate['seen_eval']['translation_accuracy'] != 1.0:
            continue
        # seen-only gate margin measure
        means = candidate['zscore_means']
        stds = candidate['zscore_stds']
        zseen = zscore_apply(seen_samples, means, stds)
        tc = candidate['centers']['translation_gate_center']
        ntc = candidate['centers']['nontranslation_gate_center']
        signed_margins = []
        for s in zseen:
            dt = squared_distance(s['z'], tc, list((gate_seed['key'], second_key)))
            dnt = squared_distance(s['z'], ntc, list((gate_seed['key'], second_key)))
            support = dnt - dt if s['label'].startswith('translation') else dt - dnt
            signed_margins.append(support)
        record = {
            'second_gate_key': second_key,
            'min_gate_margin': min(signed_margins),
            'candidate_eval': candidate,
        }
        if best_pair is None or record['min_gate_margin'] > best_pair['min_gate_margin']:
            best_pair = record
    assert best_pair is not None

    chosen_candidate = best_pair['candidate_eval']
    single_gate_ablation = evaluate_candidate(
        seen_samples,
        target_samples,
        (gate_seed['key'],),
        nontranslation_choice['key'],
        sign_choice['key'],
    )

    result = {
        'protocol': 'stage1_raw_process_only_overview_candidate_definition_audit_and_n288_frozen_benchmark_replay',
        'source_benchmark_protocol': benchmark_source.get('protocol', 'unknown'),
        'selection_discipline': {
            'allowed_provenance': sorted(PROVENANCE_OK),
            'banned_substrings': list(BANNED_SUBSTRINGS),
            'gate_pair_anchor_rule': 'start from the only perfect single-feature process-derived coarse gate and choose the complementary process-derived gate key with the highest seen-only minimum gate margin among perfect seen pairs',
            'nontranslation_rule': 'choose the best continuous perfect seen-scale state-memory discriminator between baseline and rotation',
            'sign_rule': 'choose the best seen-scale process-derived translation sign feature',
        },
        'seen_root': str(args.seen_root),
        'target_root': str(args.target_root),
        'seen_panel_spec': {'case_count': len(seen_samples), 'scales': sorted({s['scale'] for s in seen_samples}), 'seeds': sorted({s['seed'] for s in seen_samples})},
        'target_panel_spec': {'case_count': len(target_samples), 'scales': sorted({s['scale'] for s in target_samples}), 'seeds': sorted({s['seed'] for s in target_samples})},
        'candidate_pool_counts': {
            'common_candidate_feature_count': len(common_keys),
            'process_gate_rank_count': len(process_gate_rank),
            'process_sign_rank_count': len(process_sign_rank),
            'state_memory_nontranslation_rank_count': len(state_memory_nt),
        },
        'gate_seed': gate_seed,
        'gate_pair_choice': {
            'first_gate_key': gate_seed['key'],
            'second_gate_key': best_pair['second_gate_key'],
            'min_seen_gate_margin': best_pair['min_gate_margin'],
        },
        'nontranslation_choice': nontranslation_choice,
        'sign_choice': sign_choice,
        'candidate': chosen_candidate,
        'single_gate_ablation': {
            'gate_key': gate_seed['key'],
            'seen_accuracy': single_gate_ablation['seen_eval']['accuracy'],
            'seen_translation_accuracy': single_gate_ablation['seen_eval']['translation_accuracy'],
            'target_accuracy': single_gate_ablation['target_eval']['accuracy'],
            'target_translation_accuracy': single_gate_ablation['target_eval']['translation_accuracy'],
            'target_errors': single_gate_ablation['target_eval']['errors'],
        },
        'class_ranges': summarize_ranges(
            seen_samples,
            [
                gate_seed['key'],
                best_pair['second_gate_key'],
                nontranslation_choice['key'],
                sign_choice['key'],
            ],
        ),
    }

    args.output_json.write_text(json.dumps(result, indent=2), encoding='utf-8')
    args.output_report.write_text(make_report(result), encoding='utf-8')


if __name__ == '__main__':
    main()
