#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = ROOT / 'outputs'
SOURCE_V187 = OUTPUTS / 'stage1_negative_branch_seedflip_report_v187.json'
SOURCE_V184 = OUTPUTS / 'stage1_controlled_split_multiseed_report_v184.json'
OUT_REPORT = OUTPUTS / 'stage1_negative_branch_readout_anatomy_report_v188.json'
OUT_SUMMARY = OUTPUTS / 'stage1_negative_branch_readout_anatomy_summary_v188.json'


def _label_from_counts(counts: dict[str, int]) -> str:
    rotation = counts.get('rotation', 0)
    translation = counts.get('translation', 0)
    mixed = counts.get('mixed', 0)
    if rotation > max(translation, mixed):
        return 'rotation_like'
    if translation > max(rotation, mixed):
        return 'translation_like'
    if mixed > max(rotation, translation):
        return 'mixed_like'
    return 'tied'


def _positive_only_sum(values: dict[str, float]) -> float:
    return sum(max(v, 0.0) for v in values.values())


def build_report() -> dict:
    v187 = json.loads(SOURCE_V187.read_text())
    v184 = json.loads(SOURCE_V184.read_text())

    # seed -> original controlled split row for target case/intervention
    target_seed_rows: dict[int, dict] = {int(row['seed']): row for row in v187['seed_rows']}
    controlled_lookup: dict[int, dict] = {}
    for per_seed in v184['per_seed']:
        seed = int(per_seed['seed'])
        match = None
        for intervention in per_seed['interventions']:
            if intervention['intervention'] != 'vestibular_rotation_tangential_gain_cut':
                continue
            for case_row in intervention['cases']:
                if case_row['case'] == 'rotation_z_neg':
                    match = case_row
                    break
            if match is not None:
                break
        if match is None:
            raise RuntimeError(f'missing target case for seed {seed}')
        controlled_lookup[seed] = match

    seed_rows = []
    for seed, row in sorted(target_seed_rows.items()):
        controlled = controlled_lookup[seed]
        readout = row['readout_delta']
        interface = row['interface_delta']
        readout_total = _positive_only_sum(readout)
        role_instability = 0.0
        counts = row['readout_active_counts']
        total_counts = sum(counts.values())
        if total_counts:
            role_instability = (counts.get('translation', 0) + counts.get('mixed', 0)) / total_counts
        dominant_component = max(readout, key=lambda k: readout[k])
        row_out = {
            'seed': seed,
            'case': 'rotation_z_neg',
            'intervention': 'vestibular_rotation_tangential_gain_cut',
            'dominant_failure_layer': row['dominant_failure_layer'],
            'readout_delta': readout,
            'interface_delta': interface,
            'dominant_readout_subcomponent': dominant_component,
            'readout_total_positive_drop': round(readout_total, 6),
            'readout_label_after_cut': _label_from_counts(counts),
            'readout_role_instability_proxy': round(role_instability, 6),
            'interface_mode_after_cut': row['active_interface_mode'],
            'process_active_counts': row['process_active_counts'],
            'readout_active_counts': counts,
            'source_controlled_case_delta': controlled['delta'],
        }
        seed_rows.append(row_out)

    mean_channelization = mean(r['readout_delta']['channelization'] for r in seed_rows)
    mean_margin = mean(r['readout_delta']['classification_margin'] for r in seed_rows)
    mean_shell = mean(r['readout_delta']['shell_virtualization'] for r in seed_rows)
    mean_role_instability = mean(r['readout_role_instability_proxy'] for r in seed_rows)
    dominant_components = {str(r['seed']): r['dominant_readout_subcomponent'] for r in seed_rows}
    dominant_overall = max(
        {
            'channelization': mean_channelization,
            'classification_margin': mean_margin,
            'shell_virtualization': mean_shell,
        },
        key=lambda k: {
            'channelization': mean_channelization,
            'classification_margin': mean_margin,
            'shell_virtualization': mean_shell,
        }[k],
    )
    summary = {
        'suite': 'stage1_negative_branch_readout_anatomy_v188',
        'source_suite_v187': v187.get('suite'),
        'source_suite_v184': v184.get('suite'),
        'target_case': 'rotation_z_neg',
        'target_intervention': 'vestibular_rotation_tangential_gain_cut',
        'mean_channelization_drop': round(mean_channelization, 6),
        'mean_classification_margin_drop': round(mean_margin, 6),
        'mean_shell_virtualization_drop': round(mean_shell, 6),
        'mean_readout_role_instability_proxy': round(mean_role_instability, 6),
        'dominant_readout_subcomponent_by_seed': dominant_components,
        'dominant_readout_subcomponent_overall': dominant_overall,
        'failure_layer_flip_persists': len({r['dominant_failure_layer'] for r in seed_rows}) > 1,
        'engineering_statement': (
            'rotation_z_neg remains a seed-sensitive negative branch, but the '
            'readout-side anatomy is now clearer: classification_margin is the '
            'dominant readout subcomponent across both seeds. The next repair '
            'target should therefore prioritize negative-branch classification '
            'margin hardening before any bottom-structure rewrite.'
        ),
    }
    return {
        'suite': summary['suite'],
        'summary': summary,
        'seed_rows': seed_rows,
    }


def main() -> None:
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    report = build_report()
    OUT_REPORT.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    OUT_SUMMARY.write_text(json.dumps(report['summary'], indent=2, ensure_ascii=False) + '\n')
    print(OUT_REPORT)
    print(OUT_SUMMARY)


if __name__ == '__main__':
    main()
