from __future__ import annotations

import argparse
import json
from pathlib import Path

from cell_sphere_core.stage2.gate import apply_origin_gate, load_json


def main() -> int:
    parser = argparse.ArgumentParser(description='Apply an origin-aware gate over the v157 origin comparator report.')
    parser.add_argument('--report', type=Path, default=Path('outputs/origin_aware_comparator_v157/origin_aware_comparator_report_v157.json'))
    parser.add_argument('--outdir', type=Path, default=Path('outputs/stage2_origin_aware_gate_v158'))
    args = parser.parse_args()

    report = load_json(args.report)
    gated = apply_origin_gate(report)

    args.outdir.mkdir(parents=True, exist_ok=True)
    report_path = args.outdir / 'stage2_origin_aware_gate_report_v158.json'
    summary_path = args.outdir / 'stage2_origin_aware_gate_summary_v158.json'
    md_path = args.outdir / 'STAGE2_ORIGIN_AWARE_GATE_v158.md'
    report_path.write_text(json.dumps(gated, indent=2, ensure_ascii=False), encoding='utf-8')
    summary_path.write_text(json.dumps(gated['summary'], indent=2, ensure_ascii=False), encoding='utf-8')

    max_case = gated['summary'].get('max_severity_gate_case') or {}
    md = f'''# STAGE2 ORIGIN AWARE GATE v158

## Summary
- rows audited: {gated['summary']['num_rows']}
- allow-stage2-promotion count: {gated['summary']['allow_stage2_promotion_count']}
- placeholder-ledger count: {gated['summary']['require_placeholder_ledger_count']}
- manual-review count: {gated['summary']['require_manual_review_count']}
- gate actions: {json.dumps(gated['summary']['gate_action_counts'], ensure_ascii=False)}

## Strongest gate case
- scale: {max_case.get('scale')}
- seed: {max_case.get('seed')}
- case: {max_case.get('case')}
- action: {max_case.get('gate_action')}
- severity: {max_case.get('severity_score')}

## Interpretation
This gate converts the origin-aware comparator into an operational stage-2 policy. Cases that are dominated by origin-induced representation rewrite are not allowed to silently promote new stage-2 interpretations; they are diverted into placeholder-ledger handling instead.
'''
    md_path.write_text(md, encoding='utf-8')
    print(json.dumps({'report': str(report_path), 'summary': str(summary_path), 'markdown': str(md_path), 'gate_action_counts': gated['summary']['gate_action_counts']}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
