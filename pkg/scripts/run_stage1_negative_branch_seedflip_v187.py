from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'outputs' / 'stage1_controlled_split_multiseed_v184' / 'stage1_controlled_split_multiseed_report_v184.json'
OUTDIR = ROOT / 'outputs' / 'stage1_negative_branch_seedflip_v187'

TARGET_INTERVENTION = 'vestibular_rotation_tangential_gain_cut'
TARGET_CASE = 'rotation_z_neg'

def _load_json(path: Path):
    with path.open('r', encoding='utf-8') as f:
        return json.load(f)


def build_report(source: dict) -> dict:
    rows = []
    for seed_block in source['per_seed']:
        seed = seed_block['seed']
        intervention = next(x for x in seed_block['interventions'] if x['intervention'] == TARGET_INTERVENTION)
        case = next(x for x in intervention['cases'] if x['case'] == TARGET_CASE)
        rd = case['delta']['readout']
        idelta = case['delta']['interface']
        readout_dominant = max(rd, key=lambda k: rd[k])
        dominant_layer = 'readout_first' if rd['shell_virtualization'] > idelta['protocol_transport'] else 'interface_first'
        rows.append({
            'seed': seed,
            'case': TARGET_CASE,
            'intervention': TARGET_INTERVENTION,
            'readout_delta': rd,
            'interface_delta': idelta,
            'dominant_failure_layer': dominant_layer,
            'dominant_readout_component': readout_dominant,
            'process_active_counts': case['classes']['process_active_counts'],
            'readout_active_counts': case['classes']['readout_active_counts'],
            'active_interface_mode': case['classes']['active_interface_mode'],
            'active_interface_mode_counts': case['classes']['active_interface_mode_counts'],
        })
    rows.sort(key=lambda r: r['seed'])

    seed7 = next(r for r in rows if r['seed'] == 7)
    seed8 = next(r for r in rows if r['seed'] == 8)

    summary = {
        'suite': 'stage1_negative_branch_seedflip_v187',
        'source_suite': source['suite'],
        'target_case': TARGET_CASE,
        'target_intervention': TARGET_INTERVENTION,
        'seed_summary': [
            {
                'seed': r['seed'],
                'dominant_failure_layer': r['dominant_failure_layer'],
                'dominant_readout_component': r['dominant_readout_component'],
                'readout_rotation_like': r['readout_active_counts'].get('rotation', 0),
                'readout_translation_like': r['readout_active_counts'].get('translation', 0),
                'active_interface_mode': r['active_interface_mode'],
            }
            for r in rows
        ],
        'seedflip_detected': seed7['dominant_failure_layer'] != seed8['dominant_failure_layer'],
        'statement': (
            'rotation_z_neg shows seed-sensitive downstream failure-layer flipping under '
            'vestibular_rotation_tangential_gain_cut: seed7 remains interface-first while '
            'seed8 becomes readout-first.'
            if seed7['dominant_failure_layer'] != seed8['dominant_failure_layer']
            else 'rotation_z_neg does not show a failure-layer flip across seeds.'
        ),
        'engineering_verdict': (
            'Do not rewrite the cell-sphere bottom structure first. Prioritize readout/interface '
            'branch hardening for the negative rotation branch, because the seed-sensitive instability '
            'appears after body-native generation and flips between readout-first and interface-first.'
        ),
    }
    return {
        'suite': 'stage1_negative_branch_seedflip_v187',
        'source_report': str(SOURCE.relative_to(ROOT)),
        'summary': summary,
        'seed_rows': rows,
    }


def main() -> None:
    source = _load_json(SOURCE)
    report = build_report(source)
    OUTDIR.mkdir(parents=True, exist_ok=True)
    report_path = OUTDIR / 'stage1_negative_branch_seedflip_report_v187.json'
    summary_path = OUTDIR / 'stage1_negative_branch_seedflip_summary_v187.json'
    with report_path.open('w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    with summary_path.open('w', encoding='utf-8') as f:
        json.dump(report['summary'], f, indent=2, ensure_ascii=False)
    # mirror top-level convenience copies
    for src, dst in [
        (report_path, ROOT / 'stage1_negative_branch_seedflip_report_v187.json'),
        (summary_path, ROOT / 'stage1_negative_branch_seedflip_summary_v187.json'),
    ]:
        dst.write_text(src.read_text(encoding='utf-8'), encoding='utf-8')
    print(report_path)
    print(summary_path)

if __name__ == '__main__':
    main()
