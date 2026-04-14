#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.gate import load_json
from cell_sphere_core.stage2.gate_integration import integrate_gate_into_stage2_results

OUTPUT_DIR = Path('outputs/stage2_configured_branch_with_origin_gate_v159')
DEFAULT_CONFIG = Path('stage2_branch/configs/stage2_default_config_v146.json')
DEFAULT_GATE_REPORT = Path('outputs/stage2_origin_aware_gate_v158/stage2_origin_aware_gate_report_v158.json')


def main() -> int:
    parser = argparse.ArgumentParser(description='Run the stage-2 configured branch and immediately apply the origin-aware promotion gate.')
    parser.add_argument('--config', default=str(DEFAULT_CONFIG))
    parser.add_argument('--gate-report', default=str(DEFAULT_GATE_REPORT))
    parser.add_argument('--steps', type=int, default=5)
    parser.add_argument('--outdir', type=Path, default=OUTPUT_DIR)
    args = parser.parse_args()

    args.outdir.mkdir(parents=True, exist_ok=True)
    raw_results = {}
    for name, stimulus in sample_stimuli().items():
        simulator = Stage2BranchSimulator(config_path=args.config)
        raw_results[name] = simulator.run(stimulus, steps=args.steps)

    gate_report = load_json(args.gate_report)
    integrated = integrate_gate_into_stage2_results(raw_results, gate_report)

    config_name = Path(args.config).stem
    report_path = args.outdir / f'{config_name}_origin_gated_results_v159.json'
    summary_path = args.outdir / f'{config_name}_origin_gated_summary_v159.json'
    md_path = args.outdir / 'STAGE2_CONFIGURED_BRANCH_WITH_ORIGIN_GATE_v159.md'

    report_path.write_text(json.dumps(integrated, indent=2, ensure_ascii=False), encoding='utf-8')
    summary_path.write_text(json.dumps(integrated['summary'], indent=2, ensure_ascii=False), encoding='utf-8')

    held = integrated['summary']['held_stimuli']
    warned = integrated['summary']['warning_stimuli']
    md = f'''# STAGE2 CONFIGURED BRANCH WITH ORIGIN GATE v159

## What this run does
This runner no longer emits a bare stage-2 result. It emits the branch result **plus** an origin-aware gate decision so that downstream use can distinguish between:
- branch outputs that are safe enough to promote,
- outputs that should only continue with an origin warning,
- outputs that must be held in the placeholder ledger because the origin switch mostly rewrites the upper representation.

## Summary
- stimuli evaluated: {integrated['summary']['num_stimuli']}
- gate actions: {json.dumps(integrated['summary']['gate_action_counts'], ensure_ascii=False)}
- held stimuli: {held}
- warning stimuli: {warned}

## Plain-language interpretation
The gate is doing one simple job: it stops the project from treating an origin-induced rewrite as if it were a new stage-2 fact. If a case is held, that means "do not promote this result upward yet; record it first and treat it as an origin-sensitive boundary." If a case is warned, that means "you may continue, but do not forget that the result depends noticeably on origin choice."
'''
    md_path.write_text(md, encoding='utf-8')
    print(json.dumps({'report': str(report_path), 'summary': str(summary_path), 'markdown': str(md_path), 'gate_action_counts': integrated['summary']['gate_action_counts']}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
