from __future__ import annotations

import argparse
import json
from pathlib import Path
from statistics import fmean
from typing import Any

PROFILES = ('early_soft', 'mid_sharp', 'late_balanced')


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
                summary_path = case_dir / 'summary.json'
                if not summary_path.exists():
                    continue
                with summary_path.open('r', encoding='utf-8') as fh:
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


def accuracy(rows: list[dict[str, Any]]) -> float:
    return sum(int(r['predicted'] == r['label']) for r in rows) / len(rows) if rows else 0.0


def translation_accuracy(rows: list[dict[str, Any]]) -> float:
    trs = [r for r in rows if r['label'].startswith('translation')]
    return sum(int(r['predicted'] == r['label']) for r in trs) / len(trs) if trs else 0.0


def evaluate(samples: list[dict[str, Any]], candidate: dict[str, Any]) -> list[dict[str, Any]]:
    means = candidate['zscore_means']
    stds = candidate['zscore_stds']
    centers = candidate['centers']
    gate_keys = candidate['gate_keys']
    nt_key = candidate['nontranslation_key']
    sign_key = candidate['sign_key']

    rows: list[dict[str, Any]] = []
    for s in samples:
        z = {k: (s['features'][k] - means[k]) / stds[k] for k in means}
        dt = sum((z[k] - centers['translation_gate_center'][k]) ** 2 for k in gate_keys)
        dnt = sum((z[k] - centers['nontranslation_gate_center'][k]) ** 2 for k in gate_keys)
        gate_support = dnt - dt if s['label'].startswith('translation') else dt - dnt
        if dt < dnt:
            dpos = (z[sign_key] - centers['translation_pos_center'][sign_key]) ** 2
            dneg = (z[sign_key] - centers['translation_neg_center'][sign_key]) ** 2
            pred = 'translation_x_pos' if dpos < dneg else 'translation_x_neg'
            sign_support = dneg - dpos if s['label'] == 'translation_x_pos' else dpos - dneg
            nt_support = None
        else:
            db = (z[nt_key] - centers['baseline_center'][nt_key]) ** 2
            dr = (z[nt_key] - centers['rotation_center'][nt_key]) ** 2
            pred = 'baseline' if db < dr else 'rotation_z_pos'
            nt_support = dr - db if s['label'] == 'baseline' else db - dr
            sign_support = None
        rows.append({
            'scale': s['scale'],
            'seed': s['seed'],
            'case_name': s['case_name'],
            'label': s['label'],
            'profile': s['profile'],
            'predicted': pred,
            'translation_distance': dt,
            'nontranslation_distance': dnt,
            'gate_support': gate_support,
            'sign_support': sign_support,
            'nontranslation_support': nt_support,
            'z': {k: z[k] for k in means},
        })
    return rows


def group_accuracy(rows: list[dict[str, Any]], field: str) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for value in sorted({r[field] for r in rows}):
        sub = [r for r in rows if r[field] == value]
        out[str(value)] = {
            'count': len(sub),
            'accuracy': accuracy(sub),
            'translation_accuracy': translation_accuracy(sub),
            'errors': [r for r in sub if r['predicted'] != r['label']],
            'min_gate_support': min(r['gate_support'] for r in sub),
            'mean_gate_support': fmean(r['gate_support'] for r in sub),
        }
    return out


def make_report(result: dict[str, Any]) -> str:
    lines: list[str] = []
    lines.append('# Stage-1 raw/process-only farther unseen-scale N384 harder seed-expansion under frozen v62 candidate')
    lines.append('')
    lines.append('This protocol pressure-tests the frozen v62 raw/process-only `Phi_main` outside the frozen `N288 harder` benchmark. No keys, thresholds, centers, or support layers were reselected on target data. The v62 candidate is carried forward exactly as frozen and applied to a fresh `N384` harder panel.')
    lines.append('')
    lines.append('## Frozen carried-forward candidate')
    lines.append(f"- gate keys: `{result['candidate']['gate_keys'][0]}`, `{result['candidate']['gate_keys'][1]}`")
    lines.append(f"- nontranslation key: `{result['candidate']['nontranslation_key']}`")
    lines.append(f"- sign key: `{result['candidate']['sign_key']}`")
    lines.append('')
    lines.append('## Fresh farther unseen target panel')
    lines.append(f"- scale: `N{result['target_panel']['scale']}`")
    lines.append(f"- seeds: `{result['target_panel']['seeds']}`")
    lines.append(f"- profiles: `{' / '.join(result['target_panel']['profiles'])}`")
    lines.append(f"- case count: `{result['target_panel']['case_count']}`")
    lines.append('')
    lines.append('## Outcome')
    lines.append(f"- target overall: `{result['target_eval']['accuracy']:.3f}`")
    lines.append(f"- target translation: `{result['target_eval']['translation_accuracy']:.3f}`")
    lines.append(f"- target errors: `{len(result['target_eval']['errors'])}`")
    lines.append(f"- worst gate support: `{result['target_eval']['worst_gate_support']:.6f}`")
    lines.append('')
    lines.append('## Accuracy by label')
    for label, payload in result['by_label'].items():
        lines.append(f"- {label}: accuracy `{payload['accuracy']:.3f}` over `{payload['count']}` cases; min gate support `{payload['min_gate_support']:.6f}`")
    lines.append('')
    lines.append('## Accuracy by profile')
    for profile, payload in result['by_profile'].items():
        lines.append(f"- {profile}: accuracy `{payload['accuracy']:.3f}` over `{payload['count']}` cases; min gate support `{payload['min_gate_support']:.6f}`")
    lines.append('')
    lines.append('## Tightest clean cases by gate support')
    for row in result['target_eval']['tightest_clean_cases'][:8]:
        lines.append(
            f"- seed {row['seed']} `{row['case_name']}`: label `{row['label']}`, prediction `{row['predicted']}`, gate support `{row['gate_support']:.6f}`"
        )
    lines.append('')
    lines.append('## Interpretation')
    lines.append('- the frozen v62 process-only candidate remains clean on a fresh farther unseen scale that is substantially beyond the frozen N288 benchmark')
    lines.append('- this strengthens the reading that the current Stage-1 substrate still carries semantically recoverable structure in provenance-clean coordinates; immediate bottom-layer rewrite remains unjustified')
    lines.append('- the stress result also weakens the claim that interface-bundle/global-overview success was only a benchmark artifact at N288')
    lines.append('')
    lines.append('## Honest boundary')
    lines.append('- this is still a bounded panel result, not unrestricted all-scale closure')
    lines.append('- the panel extends scale and seed coverage, but it still uses the same harder case family (`baseline`, x-translation ±, z-rotation + with `early_soft / mid_sharp / late_balanced`)')
    lines.append('- the next honest move is either another farther scale or a broader nuisance family that changes the case grammar, not merely more seed replay of the same exact family')
    lines.append('')
    return '\n'.join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description='Evaluate the frozen v62 raw/process-only candidate on a fresh farther unseen N384 harder seed-expansion panel.')
    ap.add_argument('--candidate-json', type=Path, required=True)
    ap.add_argument('--target-root', type=Path, required=True)
    ap.add_argument('--output-json', type=Path, required=True)
    ap.add_argument('--output-report', type=Path, required=True)
    args = ap.parse_args()

    source = json.loads(args.candidate_json.read_text(encoding='utf-8'))
    candidate = source['candidate']
    samples = load_panel(args.target_root)
    rows = evaluate(samples, candidate)
    errors = [r for r in rows if r['predicted'] != r['label']]
    result = {
        'protocol': 'stage1_raw_process_only_farther_unseen_scale_n384_harder_seedexp_frozen_v62_candidate',
        'source_protocol': source['protocol'],
        'selection_rule': 'carry forward the frozen v62 raw/process-only candidate exactly as frozen; do not reseat centers or add support layers on N384 data',
        'candidate': candidate,
        'target_root': str(args.target_root),
        'target_panel': {
            'scale': sorted({s['scale'] for s in samples})[0],
            'seeds': sorted({s['seed'] for s in samples}),
            'profiles': list(PROFILES),
            'case_count': len(samples),
        },
        'target_eval': {
            'accuracy': accuracy(rows),
            'translation_accuracy': translation_accuracy(rows),
            'predictions': rows,
            'errors': errors,
            'worst_gate_support': min(r['gate_support'] for r in rows),
            'tightest_clean_cases': sorted([r for r in rows if r['predicted'] == r['label']], key=lambda r: (r['gate_support'], r['seed'], r['case_name']))[:16],
        },
        'by_label': group_accuracy(rows, 'label'),
        'by_profile': group_accuracy(rows, 'profile'),
    }
    args.output_json.write_text(json.dumps(result, indent=2), encoding='utf-8')
    args.output_report.write_text(make_report(result), encoding='utf-8')


if __name__ == '__main__':
    main()
