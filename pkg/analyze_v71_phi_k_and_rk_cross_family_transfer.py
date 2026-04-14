from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from statistics import fmean
from typing import Any, Iterable

FIRST_PROFILES = ('early_sharp', 'mid_balanced', 'late_soft')
SECOND_PROFILES = ('early_balanced', 'mid_soft', 'late_sharp')
LABELS = ('baseline', 'rotation_z_pos', 'translation_x_neg', 'translation_x_pos')


def semantic_label(case_name: str) -> str:
    if case_name.startswith('translation_x_pos'):
        return 'translation_x_pos'
    if case_name.startswith('translation_x_neg'):
        return 'translation_x_neg'
    if case_name.startswith('rotation_z_pos'):
        return 'rotation_z_pos'
    return 'baseline'


def profile_label(case_name: str, profiles: tuple[str, ...]) -> str:
    for p in profiles:
        if case_name.endswith(p):
            return p
    return 'baseline'


def profile_phase(profile: str) -> str:
    if profile == 'baseline':
        return 'baseline'
    head = profile.split('_', 1)[0]
    if head in ('early', 'mid', 'late'):
        return head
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


def load_panel(panel_root: Path, profiles: tuple[str, ...]) -> list[dict[str, Any]]:
    samples: list[dict[str, Any]] = []
    for scale_dir in sorted(panel_root.glob('N*')):
        scale = int(scale_dir.name[1:])
        for seed_dir in sorted(scale_dir.glob('seed_*')):
            seed = int(seed_dir.name.split('_')[1])
            for case_dir in sorted(seed_dir.iterdir()):
                summary_path = case_dir / 'summary.json'
                if not summary_path.exists():
                    continue
                summary = json.loads(summary_path.read_text(encoding='utf-8'))
                profile = profile_label(case_dir.name, profiles)
                samples.append(
                    {
                        'scale': scale,
                        'seed': seed,
                        'case_name': case_dir.name,
                        'label': semantic_label(case_dir.name),
                        'profile': profile,
                        'phase': profile_phase(profile),
                        'features': flatten_numeric(summary),
                    }
                )
    return samples


def accuracy(rows: Iterable[dict[str, Any]]) -> float:
    rows = list(rows)
    return sum(int(r['predicted'] == r['label']) for r in rows) / len(rows) if rows else 0.0


def translation_accuracy(rows: Iterable[dict[str, Any]]) -> float:
    trs = [r for r in rows if r['label'].startswith('translation')]
    return sum(int(r['predicted'] == r['label']) for r in trs) / len(trs) if trs else 0.0


def _mean_map(rows: list[dict[str, Any]], keys: list[str]) -> dict[str, float]:
    return {k: fmean([r['features'][k] for r in rows]) if rows else 0.0 for k in keys}


def build_source_offsets(source_samples: list[dict[str, Any]], keys: list[str]) -> dict[str, dict[str, dict[str, float]]]:
    exact_profiles = sorted({s['profile'] for s in source_samples})
    exact = {
        profile: _mean_map([s for s in source_samples if s['profile'] == profile], keys)
        for profile in exact_profiles
    }
    phases = sorted({s['phase'] for s in source_samples})
    phase = {
        phase_name: _mean_map([s for s in source_samples if s['phase'] == phase_name], keys)
        for phase_name in phases
    }
    return {'exact_profile_offsets': exact, 'phase_slot_offsets': phase}


def transform_samples(
    source_samples: list[dict[str, Any]],
    target_samples: list[dict[str, Any]],
    candidate: dict[str, Any],
    mode: str,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    keys = [*candidate['gate_keys'], candidate['nontranslation_key'], candidate['sign_key']]
    offsets = build_source_offsets(source_samples, keys) if mode in ('k1_profile_centered', 'k2_profile_centered_gate_radial') else None

    def base_feature_source(sample: dict[str, Any], key: str) -> float:
        value = sample['features'][key]
        if offsets is not None:
            value -= offsets['exact_profile_offsets'][sample['profile']][key]
        return value

    def base_feature_target(sample: dict[str, Any], key: str) -> float:
        value = sample['features'][key]
        if offsets is not None:
            value -= offsets['phase_slot_offsets'][sample['phase']][key]
        return value

    mu = {k: fmean([base_feature_source(s, k) for s in source_samples]) for k in keys}
    sd: dict[str, float] = {}
    for k in keys:
        vals = [base_feature_source(s, k) for s in source_samples]
        var = fmean([(v - mu[k]) ** 2 for v in vals]) if vals else 0.0
        sd[k] = math.sqrt(var) if var > 1e-9 else 1.0

    gate_keys = candidate['gate_keys']

    def z_of(sample: dict[str, Any], is_source: bool) -> dict[str, float]:
        base = base_feature_source if is_source else base_feature_target
        z = {k: (base(sample, k) - mu[k]) / sd[k] for k in keys}
        if mode == 'k2_profile_centered_gate_radial':
            gx, gy = z[gate_keys[0]], z[gate_keys[1]]
            r = math.sqrt(gx * gx + gy * gy)
            if r > 1e-9:
                z[gate_keys[0]] = gx / r
                z[gate_keys[1]] = gy / r
        return z

    z_source = [{**s, 'z': z_of(s, True)} for s in source_samples]
    z_target = [{**s, 'z': z_of(s, False)} for s in target_samples]

    source_by_label = {label: [s for s in z_source if s['label'] == label] for label in LABELS}
    centers = {
        'translation_gate_center': {
            k: fmean([s['z'][k] for s in z_source if s['label'].startswith('translation')])
            for k in gate_keys
        },
        'nontranslation_gate_center': {
            k: fmean([s['z'][k] for s in z_source if not s['label'].startswith('translation')])
            for k in gate_keys
        },
        'translation_pos_center': {
            candidate['sign_key']: fmean([s['z'][candidate['sign_key']] for s in source_by_label['translation_x_pos']])
        },
        'translation_neg_center': {
            candidate['sign_key']: fmean([s['z'][candidate['sign_key']] for s in source_by_label['translation_x_neg']])
        },
        'baseline_center': {
            candidate['nontranslation_key']: fmean([s['z'][candidate['nontranslation_key']] for s in source_by_label['baseline']])
        },
        'rotation_center': {
            candidate['nontranslation_key']: fmean([s['z'][candidate['nontranslation_key']] for s in source_by_label['rotation_z_pos']])
        },
    }

    full_centers: dict[str, dict[str, float]] = {
        label: {k: fmean([s['z'][k] for s in source_by_label[label]]) for k in keys}
        for label in LABELS
    }

    support_radii: dict[str, dict[str, float]] = {}
    for label in LABELS:
        dists = [
            math.sqrt(sum((s['z'][k] - full_centers[label][k]) ** 2 for k in keys))
            for s in source_by_label[label]
        ]
        dists = sorted(dists)
        q95_index = max(0, min(len(dists) - 1, math.ceil(0.95 * len(dists)) - 1))
        support_radii[label] = {
            'max_radius': dists[-1],
            'q95_radius': dists[q95_index],
            'mean_radius': fmean(dists),
        }

    meta = {
        'keys': keys,
        'mode': mode,
        'zscore_mu': mu,
        'zscore_sd': sd,
        'offsets': offsets,
        'centers': centers,
        'full_centers': full_centers,
        'support_radii': support_radii,
    }
    return z_source, z_target, meta


def predict_row(zrow: dict[str, Any], candidate: dict[str, Any], centers: dict[str, Any]) -> str:
    gate_keys = candidate['gate_keys']
    nt_key = candidate['nontranslation_key']
    sign_key = candidate['sign_key']
    z = zrow['z']
    dt = sum((z[k] - centers['translation_gate_center'][k]) ** 2 for k in gate_keys)
    dnt = sum((z[k] - centers['nontranslation_gate_center'][k]) ** 2 for k in gate_keys)
    if dt < dnt:
        dpos = (z[sign_key] - centers['translation_pos_center'][sign_key]) ** 2
        dneg = (z[sign_key] - centers['translation_neg_center'][sign_key]) ** 2
        return 'translation_x_pos' if dpos < dneg else 'translation_x_neg'
    db = (z[nt_key] - centers['baseline_center'][nt_key]) ** 2
    dr = (z[nt_key] - centers['rotation_center'][nt_key]) ** 2
    return 'baseline' if db < dr else 'rotation_z_pos'


def euclidean_distance(z: dict[str, float], center: dict[str, float], keys: list[str]) -> float:
    return math.sqrt(sum((z[k] - center[k]) ** 2 for k in keys))


def evaluate_target(
    z_target: list[dict[str, Any]],
    candidate: dict[str, Any],
    meta: dict[str, Any],
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    keys = meta['keys']
    centers = meta['centers']
    full_centers = meta['full_centers']
    support_radii = meta['support_radii']
    for sample in z_target:
        pred = predict_row(sample, candidate, centers)
        true_label = sample['label']
        true_distance = euclidean_distance(sample['z'], full_centers[true_label], keys)
        pred_distance = euclidean_distance(sample['z'], full_centers[pred], keys)
        support_margin = support_radii[true_label]['max_radius'] - true_distance
        within_support = support_margin >= -1e-12
        if pred == true_label and within_support:
            residual_kind = 'covered'
        elif pred != true_label:
            residual_kind = 'semantic_miss'
        else:
            residual_kind = 'support_exit'
        rows.append(
            {
                'seed': sample['seed'],
                'case_name': sample['case_name'],
                'label': true_label,
                'profile': sample['profile'],
                'phase': sample['phase'],
                'predicted': pred,
                'phi_covered': residual_kind == 'covered',
                'residual_kind': residual_kind,
                'true_center_distance': true_distance,
                'pred_center_distance': pred_distance,
                'support_margin': support_margin,
                'within_source_support': within_support,
                'z': {k: sample['z'][k] for k in keys},
            }
        )
    return rows


def occupancy(rows: list[dict[str, Any]], field: str) -> dict[str, dict[str, float]]:
    total = len(rows)
    out: dict[str, dict[str, float]] = {}
    for value in sorted({r[field] for r in rows}):
        count = sum(1 for r in rows if r[field] == value)
        out[str(value)] = {'count': count, 'ratio': (count / total) if total else 0.0}
    return out


def summarize_rows(rows: list[dict[str, Any]]) -> dict[str, Any]:
    total = len(rows)
    phi_rows = [r for r in rows if r['phi_covered']]
    residual_rows = [r for r in rows if not r['phi_covered']]
    semantic_rows = [r for r in rows if r['residual_kind'] == 'semantic_miss']
    support_exit_rows = [r for r in rows if r['residual_kind'] == 'support_exit']

    by_label: dict[str, dict[str, Any]] = {}
    for label in LABELS:
        subset = [r for r in rows if r['label'] == label]
        if not subset:
            continue
        by_label[label] = {
            'count': len(subset),
            'accuracy': accuracy(subset),
            'phi_cover_ratio': sum(int(r['phi_covered']) for r in subset) / len(subset),
            'residual_ratio': sum(int(not r['phi_covered']) for r in subset) / len(subset),
            'support_exit_ratio': sum(int(r['residual_kind'] == 'support_exit') for r in subset) / len(subset),
            'semantic_error_ratio': sum(int(r['residual_kind'] == 'semantic_miss') for r in subset) / len(subset),
        }

    by_profile: dict[str, dict[str, Any]] = {}
    for profile in sorted({r['profile'] for r in rows}):
        subset = [r for r in rows if r['profile'] == profile]
        by_profile[profile] = {
            'count': len(subset),
            'accuracy': accuracy(subset),
            'phi_cover_ratio': sum(int(r['phi_covered']) for r in subset) / len(subset),
            'residual_ratio': sum(int(not r['phi_covered']) for r in subset) / len(subset),
            'support_exit_ratio': sum(int(r['residual_kind'] == 'support_exit') for r in subset) / len(subset),
            'semantic_error_ratio': sum(int(r['residual_kind'] == 'semantic_miss') for r in subset) / len(subset),
        }

    hardest_phi = sorted(phi_rows, key=lambda r: (r['support_margin'], r['seed'], r['case_name']))[:12]
    residual_examples = sorted(residual_rows, key=lambda r: (r['support_margin'], r['seed'], r['case_name']))[:20]

    return {
        'case_count': total,
        'accuracy': accuracy(rows),
        'translation_accuracy': translation_accuracy(rows),
        'phi_cover_ratio': len(phi_rows) / total if total else 0.0,
        'residual_ratio': len(residual_rows) / total if total else 0.0,
        'semantic_error_ratio': len(semantic_rows) / total if total else 0.0,
        'support_exit_ratio': len(support_exit_rows) / total if total else 0.0,
        'true_label_occupancy': occupancy(rows, 'label'),
        'predicted_label_occupancy': occupancy(rows, 'predicted'),
        'residual_kind_occupancy': occupancy(rows, 'residual_kind'),
        'by_label': by_label,
        'by_profile': by_profile,
        'hardest_phi_cases': hardest_phi,
        'residual_examples': residual_examples,
        'rows': rows,
    }


def analyze_direction(
    source_name: str,
    source_root: Path,
    source_profiles: tuple[str, ...],
    target_name: str,
    target_root: Path,
    target_profiles: tuple[str, ...],
    candidate: dict[str, Any],
) -> dict[str, Any]:
    source_samples = load_panel(source_root, source_profiles)
    target_samples = load_panel(target_root, target_profiles)
    out: dict[str, Any] = {
        'source_family': source_name,
        'target_family': target_name,
        'source_panel': {
            'root': str(source_root),
            'scale': sorted({s['scale'] for s in source_samples})[0],
            'seeds': sorted({s['seed'] for s in source_samples}),
            'profiles': list(source_profiles),
            'cases': len(source_samples),
        },
        'target_panel': {
            'root': str(target_root),
            'scale': sorted({s['scale'] for s in target_samples})[0],
            'seeds': sorted({s['seed'] for s in target_samples}),
            'profiles': list(target_profiles),
            'cases': len(target_samples),
        },
        'k_family': {},
    }
    for mode in ('k0_raw_standardized', 'k1_profile_centered', 'k2_profile_centered_gate_radial'):
        z_source, z_target, meta = transform_samples(source_samples, target_samples, candidate, mode)
        target_rows = evaluate_target(z_target, candidate, meta)
        out['k_family'][mode] = {
            'transfer_convention': {
                'mode': mode,
                'source_fit': 'fit standardization and class centers on the source family only',
                'target_application': (
                    'apply exact source-profile offsets on source rows and phase-slot-mapped source offsets on target rows'
                    if mode in ('k1_profile_centered', 'k2_profile_centered_gate_radial')
                    else 'apply source-family standardization only'
                ),
                'radial_gate_normalization': mode == 'k2_profile_centered_gate_radial',
            },
            'source_support_radii': meta['support_radii'],
            'source_offsets': meta['offsets'],
            'target_eval': summarize_rows(target_rows),
        }
    return out


def compare_directions(direction_a: dict[str, Any], direction_b: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for mode in direction_a['k_family'].keys():
        a = direction_a['k_family'][mode]['target_eval']
        b = direction_b['k_family'][mode]['target_eval']
        out[mode] = {
            'mean_accuracy': (a['accuracy'] + b['accuracy']) / 2.0,
            'mean_translation_accuracy': (a['translation_accuracy'] + b['translation_accuracy']) / 2.0,
            'mean_phi_cover_ratio': (a['phi_cover_ratio'] + b['phi_cover_ratio']) / 2.0,
            'mean_residual_ratio': (a['residual_ratio'] + b['residual_ratio']) / 2.0,
            'mean_support_exit_ratio': (a['support_exit_ratio'] + b['support_exit_ratio']) / 2.0,
            'mean_semantic_error_ratio': (a['semantic_error_ratio'] + b['semantic_error_ratio']) / 2.0,
        }
    return out


def make_report(result: dict[str, Any]) -> str:
    lines: list[str] = []
    lines.append('# Stage-1 appendix-level Phi-family / k and R_k cross-family transfer + slice-occupancy audit')
    lines.append('')
    lines.append('## Why this study exists')
    lines.append('v70 opened a two-family appendix notebook and set one clear next task: cross-family transfer diagnostics for the `k` variants while keeping the frozen Stage-1 mainline unchanged. v71 executes that task and adds an explicit `Phi_k / R_k` relation audit on the observed panel slice.')
    lines.append('')
    lines.append('## Governance status')
    lines.append('- appendix-only diagnostic')
    lines.append('- frozen Stage-1 mainline unchanged')
    lines.append('- frozen feature coordinates unchanged: only the four v62 raw/process-only coordinates are used')
    lines.append('- `Phi_k` and `R_k` are audited only on the current interface-conditioned observed slice, not narrated as a partition of the total sample space')
    lines.append('')
    lines.append('## Important boundary')
    lines.append('Both N384 grammar-family panels in this audit are script-reconstructed under explicit fixed parameterizations because reusable raw roots were not preserved in the restart bundle. Therefore this report should be read as a governed reproducible reconstruction study, not as a byte-for-byte raw replay artifact.')
    lines.append('')
    lines.append('## Frozen reference candidate')
    lines.append(f"- gate keys: `{result['frozen_reference_candidate']['gate_keys'][0]}`, `{result['frozen_reference_candidate']['gate_keys'][1]}`")
    lines.append(f"- nontranslation key: `{result['frozen_reference_candidate']['nontranslation_key']}`")
    lines.append(f"- sign key: `{result['frozen_reference_candidate']['sign_key']}`")
    lines.append('')
    lines.append('## Transfer convention for `k1` / `k2`')
    lines.append('- fit source-family exact profile offsets on the source family only')
    lines.append('- when testing on the other family, transfer those offsets by shared phase slot (`early / mid / late / baseline`)')
    lines.append('- `k2` adds radial normalization only on the two coarse gate coordinates')
    lines.append('')
    for direction in result['transfer_directions']:
        lines.append(f"## Direction: {direction['source_family']} -> {direction['target_family']}")
        lines.append(f"- source profiles: `{' / '.join(direction['source_panel']['profiles'])}`")
        lines.append(f"- target profiles: `{' / '.join(direction['target_panel']['profiles'])}`")
        lines.append(f"- target observed-slice cases: `{direction['target_panel']['cases']}`")
        lines.append('')
        for mode, payload in direction['k_family'].items():
            te = payload['target_eval']
            lines.append(f"### {mode}")
            lines.append(f"- target overall accuracy: `{te['accuracy']:.3f}`")
            lines.append(f"- target translation accuracy: `{te['translation_accuracy']:.3f}`")
            lines.append(f"- `Phi_k` cover ratio on target slice: `{te['phi_cover_ratio']:.3f}`")
            lines.append(f"- `R_k` ratio on target slice: `{te['residual_ratio']:.3f}`")
            lines.append(f"- residual split: semantic miss `{te['semantic_error_ratio']:.3f}`, support-exit `{te['support_exit_ratio']:.3f}`")
            residual_top = te['residual_examples'][:4]
            if residual_top:
                lines.append('- first residual examples:')
                for row in residual_top:
                    lines.append(
                        f"  - seed {row['seed']} `{row['case_name']}`: label `{row['label']}`, pred `{row['predicted']}`, residual `{row['residual_kind']}`, support margin `{row['support_margin']:.6f}`"
                    )
            else:
                lines.append('- no target-slice residual rows under this audit definition')
            lines.append('')
    lines.append('## Symmetric mean across both transfer directions')
    for mode, payload in result['symmetric_summary'].items():
        lines.append(f"- {mode}: mean accuracy `{payload['mean_accuracy']:.3f}`, mean `Phi_k` cover `{payload['mean_phi_cover_ratio']:.3f}`, mean `R_k` ratio `{payload['mean_residual_ratio']:.3f}`, mean support-exit `{payload['mean_support_exit_ratio']:.3f}`, mean semantic miss `{payload['mean_semantic_error_ratio']:.3f}`")
    lines.append('')
    lines.append('## Reading')
    lines.append('- this audit does not try to claim that `Phi_k / R_k` partition the total sample space')
    lines.append('- it does make them measurable on a concrete observed slice: for a fixed target panel, `Phi_k` is the source-supported semantically covered mass and `R_k` is the remaining audited mass')
    lines.append('- therefore `R_k` can remain meaningful even when semantic accuracy is high, because support-exit rows and semantic-miss rows are separated rather than narratively collapsed')
    lines.append('')
    lines.append('## External-criticism relevance')
    lines.append('- provenance is improved because both panels are reconstructed from explicit scripts in this bundle')
    lines.append('- the audit is more falsifiable because cross-family transfer can fail openly and `R_k` mass is counted rather than explained away')
    lines.append('- the result is still bounded to this observed N384 slice and does not justify broad new-physics or new-paradigm claims')
    lines.append('')
    lines.append('## Next authoritative task')
    lines.append('Keep the frozen Stage-1 mainline unchanged and decide whether the `Phi_k / R_k` slice accounting should now be propagated into broader farther-scale nuisance, or whether this appendix axis first needs a stricter external reproducibility pack.')
    return '\n'.join(lines)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--candidate-json', type=Path, required=True)
    ap.add_argument('--first-root', type=Path, required=True)
    ap.add_argument('--second-root', type=Path, required=True)
    ap.add_argument('--output-json', type=Path, required=True)
    ap.add_argument('--output-report', type=Path, required=True)
    args = ap.parse_args()

    source = json.loads(args.candidate_json.read_text(encoding='utf-8'))
    candidate = source['candidate']

    first_to_second = analyze_direction(
        'first_grammar_family',
        args.first_root,
        FIRST_PROFILES,
        'second_grammar_family',
        args.second_root,
        SECOND_PROFILES,
        candidate,
    )
    second_to_first = analyze_direction(
        'second_grammar_family',
        args.second_root,
        SECOND_PROFILES,
        'first_grammar_family',
        args.first_root,
        FIRST_PROFILES,
        candidate,
    )

    result = {
        'protocol': 'stage1_phi_family_k_and_rk_cross_family_transfer_slice_occupancy',
        'status': 'appendix_only_diagnostic',
        'governance': {
            'promotable_to_mainline': False,
            'frozen_stage1_mainline_changed': False,
            'selection_mode': 'none; keep the frozen v62 raw/process-only coordinates and fit cross-family transfer diagnostics on those coordinates only',
            'interpretation_rule': 'read `Phi_k` and `R_k` as relation accounting on the current observed slice, not as a claim about the total sample space',
        },
        'frozen_reference_candidate': {
            'source_version': 'v62 raw/process-only candidate',
            'gate_keys': candidate['gate_keys'],
            'nontranslation_key': candidate['nontranslation_key'],
            'sign_key': candidate['sign_key'],
        },
        'reconstruction_boundary': {
            'first_family_root': str(args.first_root),
            'second_family_root': str(args.second_root),
            'note': 'both family roots were reconstructed under explicit fixed scripts because reusable raw roots were not preserved in the restart bundle',
        },
        'transfer_directions': [first_to_second, second_to_first],
        'symmetric_summary': compare_directions(first_to_second, second_to_first),
        'interpretation': {
            'summary': 'v71 runs the authoritative cross-family transfer task and adds explicit observed-slice accounting for `Phi_k` cover and `R_k` residual mass',
            'current_best_reading': 'the appendix can now discuss `Phi_k / R_k` as measurable relations on audited panel slices without pretending to cover the total sample space',
            'next_authoritative_task': 'decide whether to propagate slice accounting into broader farther-scale nuisance or to package a stricter external reproducibility bundle first',
        },
    }
    args.output_json.write_text(json.dumps(result, indent=2), encoding='utf-8')
    args.output_report.write_text(make_report(result), encoding='utf-8')


if __name__ == '__main__':
    main()
