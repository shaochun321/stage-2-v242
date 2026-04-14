from __future__ import annotations

import argparse
import json
from pathlib import Path

from cell_sphere_core.stage2.origin_audit import load_json, fuse_origin_reports, summarize_origin_aware_audit


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument('--v155-summary', type=str, default='outputs/origin_dual_mode_comparison_v155/origin_dual_mode_comparison_summary_v155.json')
    p.add_argument('--v156-summary', type=str, default='outputs/origin_family_prototype_v156/origin_family_prototype_summary_v156.json')
    p.add_argument('--outdir', type=str, default='outputs/origin_aware_comparator_v157')
    return p.parse_args()


def main() -> None:
    args = parse_args()
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    rows = fuse_origin_reports(load_json(args.v155_summary), load_json(args.v156_summary))
    summary = summarize_origin_aware_audit(rows)
    report = {'suite': 'origin_aware_comparator_v157', 'inputs': {'v155_summary': args.v155_summary, 'v156_summary': args.v156_summary}, 'rows': [r.to_dict() for r in rows], 'summary': summary}
    (outdir / 'origin_aware_comparator_report_v157.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    (outdir / 'origin_aware_comparator_summary_v157.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    lines = ['# ORIGIN_AWARE_COMPARATOR_v157', '', '## Summary', f"- rows: {summary['num_rows']}", f"- classification_counts: {summary['classification_counts']}", f"- max_severity_case: {summary['max_severity_case']}", '', '## Rows', '', '| scale | seed | case | class | severity | proc? | readout? | iface? | origin_shift | align_gap_delta | rationale |', '|---:|---|---|---|---:|:---:|:---:|:---:|---:|---:|---|']
    for row in rows:
        d = row.to_dict()
        lines.append(f"| {d['scale']} | {d['seed']} | {d['case']} | {d['classification']} | {d['severity_score']:.3f} | {'Y' if d['process_changed'] else 'N'} | {'Y' if d['readout_changed'] else 'N'} | {'Y' if d['interface_changed'] else 'N'} | {d['origin_shift_norm']:.4f} | {d['alignment_gap_delta']:.4f} | {d['rationale']} |")
    (outdir / 'ORIGIN_AWARE_COMPARATOR_v157.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(f'输出目录: {outdir}')
    print(f'报告: {outdir / "origin_aware_comparator_report_v157.json"}')


if __name__ == '__main__':
    main()
