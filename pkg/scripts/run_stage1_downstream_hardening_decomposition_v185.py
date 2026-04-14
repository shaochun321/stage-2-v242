from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / 'src') not in sys.path:
    sys.path.insert(0, str(ROOT / 'src'))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.run_stage1_controlled_split_multiseed_v184 import main as ensure_v184_report  # noqa: E402

OUTDIR = ROOT / 'outputs' / 'stage1_downstream_hardening_decomposition_v185'
SOURCE_CANDIDATES = [
    ROOT / 'outputs' / 'stage1_controlled_split_multiseed_v184' / 'stage1_controlled_split_multiseed_report_v184.json',
    ROOT / 'stage1_controlled_split_multiseed_report_v184.json',
]
TARGET_INTERVENTION = 'vestibular_rotation_tangential_gain_cut'


def _load_source() -> Dict[str, Any]:
    for path in SOURCE_CANDIDATES:
        if path.exists():
            return json.loads(path.read_text())
    ensure_v184_report()
    for path in SOURCE_CANDIDATES:
        if path.exists():
            return json.loads(path.read_text())
    raise FileNotFoundError('v184 multiseed report not found after regeneration')


def _dominant_label(counts: Dict[str, int]) -> str:
    if not counts:
        return 'unknown'
    return max(counts.items(), key=lambda kv: kv[1])[0]


def _case_fragility(case_row: Dict[str, Any]) -> Dict[str, Any]:
    readout_counts = case_row['classes'].get('readout_active_counts', {})
    interface_mode = case_row['classes'].get('active_interface_mode', 'unknown')
    shell_drop = float(case_row['delta']['readout']['shell_virtualization'])
    proto_drop = float(case_row['delta']['interface']['protocol_transport'])
    combined = max(shell_drop, 0.0) + max(proto_drop, 0.0)
    return {
        'case': case_row['case'],
        'readout_shell_virtualization_drop': round(shell_drop, 6),
        'interface_protocol_transport_drop': round(proto_drop, 6),
        'combined_fragility': round(combined, 6),
        'readout_dominant_label_after_cut': _dominant_label(readout_counts),
        'interface_mode_after_cut': interface_mode,
        'readout_counts_after_cut': readout_counts,
    }


def _seed_summary(seed_row: Dict[str, Any]) -> Dict[str, Any]:
    intervention = next(row for row in seed_row['interventions'] if row['intervention'] == TARGET_INTERVENTION)
    case_rows = [_case_fragility(case_row) for case_row in intervention['cases']]
    worst = max(case_rows, key=lambda row: row['combined_fragility'])
    shell_worst = max(case_rows, key=lambda row: row['readout_shell_virtualization_drop'])
    proto_worst = max(case_rows, key=lambda row: row['interface_protocol_transport_drop'])
    return {
        'seed': seed_row['seed'],
        'target_intervention': TARGET_INTERVENTION,
        'cases': case_rows,
        'worst_case_by_combined_fragility': worst['case'],
        'worst_case_by_shell_drop': shell_worst['case'],
        'worst_case_by_protocol_drop': proto_worst['case'],
    }


def _mean(values: List[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def _aggregate(seed_rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    cases = sorted({row['case'] for seed in seed_rows for row in seed['cases']})
    by_case = []
    for case in cases:
        rows = [row for seed in seed_rows for row in seed['cases'] if row['case'] == case]
        by_case.append({
            'case': case,
            'mean_readout_shell_virtualization_drop': round(_mean([row['readout_shell_virtualization_drop'] for row in rows]), 6),
            'mean_interface_protocol_transport_drop': round(_mean([row['interface_protocol_transport_drop'] for row in rows]), 6),
            'mean_combined_fragility': round(_mean([row['combined_fragility'] for row in rows]), 6),
            'seedwise_readout_labels_after_cut': {str(seed['seed']): next(r for r in seed['cases'] if r['case'] == case)['readout_dominant_label_after_cut'] for seed in seed_rows},
            'seedwise_interface_modes_after_cut': {str(seed['seed']): next(r for r in seed['cases'] if r['case'] == case)['interface_mode_after_cut'] for seed in seed_rows},
        })
    by_case.sort(key=lambda row: row['mean_combined_fragility'], reverse=True)
    return {
        'target_intervention': TARGET_INTERVENTION,
        'by_case_mean': by_case,
        'headline': (
            'v185 decomposes downstream hardening fragility across rotation_z_pos vs rotation_z_neg '
            'and shell_virtualization vs protocol_transport under the current best direct-driver cut.'
        ),
        'dominant_fragility_case_mean': by_case[0]['case'] if by_case else 'unknown',
    }


def main() -> None:
    source = _load_source()
    per_seed = [_seed_summary(seed_row) for seed_row in source['per_seed']]
    summary = _aggregate(per_seed)
    report = {
        'suite': 'stage1_downstream_hardening_decomposition_v185',
        'source_suite': source['suite'],
        'summary': summary,
        'per_seed': per_seed,
    }
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / 'stage1_downstream_hardening_decomposition_report_v185.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    (OUTDIR / 'stage1_downstream_hardening_decomposition_summary_v185.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2))
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
