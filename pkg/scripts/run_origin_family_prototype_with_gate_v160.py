#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from cell_sphere_core.stage2.gate import load_json
from cell_sphere_core.stage2.origin_family_gate_integration import integrate_gate_into_origin_family_report

DEFAULT_V156_REPORT = Path('outputs/origin_family_prototype_v156/origin_family_prototype_report_v156.json')
DEFAULT_GATE_REPORT = Path('outputs/stage2_origin_aware_gate_v158/stage2_origin_aware_gate_report_v158.json')
DEFAULT_OUTDIR = Path('outputs/origin_family_prototype_with_gate_v160')


def main() -> int:
    p = argparse.ArgumentParser(description='Attach the origin-aware promotion gate to the origin-family / envelope prototype outputs.')
    p.add_argument('--v156-report', default=str(DEFAULT_V156_REPORT))
    p.add_argument('--gate-report', default=str(DEFAULT_GATE_REPORT))
    p.add_argument('--outdir', type=Path, default=DEFAULT_OUTDIR)
    args = p.parse_args()

    args.outdir.mkdir(parents=True, exist_ok=True)
    v156_report = load_json(args.v156_report)
    gate_report = load_json(args.gate_report)
    integrated = integrate_gate_into_origin_family_report(v156_report, gate_report)

    report_path = args.outdir / 'origin_family_prototype_with_gate_report_v160.json'
    summary_path = args.outdir / 'origin_family_prototype_with_gate_summary_v160.json'
    md_path = args.outdir / 'ORIGIN_FAMILY_PROTOTYPE_WITH_GATE_v160.md'

    report_path.write_text(json.dumps(integrated, indent=2, ensure_ascii=False), encoding='utf-8')
    summary_path.write_text(json.dumps(integrated['summary'], indent=2, ensure_ascii=False), encoding='utf-8')

    md = f'''# ORIGIN FAMILY PROTOTYPE WITH GATE v160

## What changed
This runner takes the existing v156 origin-family / envelope report and immediately applies the v158 origin-aware promotion gate. The result is no longer just a comparison report. It becomes an execution report that also answers a practical question: **may this case be promoted into stage-2 claims, or must it stay in the placeholder ledger first?**

## Summary
- rows evaluated: {integrated['summary']['num_seed_case_rows']}
- gate actions: {json.dumps(integrated['summary']['gate_action_counts'], ensure_ascii=False)}
- held cases: {integrated['summary']['held_cases']}
- warning cases: {integrated['summary']['warning_cases']}

## Plain-language interpretation
This closes a gap in the current stack. Before v160, the origin family prototype could show that origin changes reorganize the upper representation, but it still left the user to decide what to do with that fact. Now the system decides automatically: hold, warn, or allow promotion.
'''
    md_path.write_text(md, encoding='utf-8')
    print(json.dumps({'report': str(report_path), 'summary': str(summary_path), 'markdown': str(md_path), 'gate_action_counts': integrated['summary']['gate_action_counts']}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
