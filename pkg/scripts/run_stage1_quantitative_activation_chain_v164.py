from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.analysis.quantitative_activation import (
    build_quantitative_activation_chain_from_traces,
    summarize_activation_chains_v164,
)
from scripts.run_process_calculator_protocol import parse_args as parse_protocol_args, run_protocol_suite

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'outputs' / 'stage1_activation_protocol_v164'
OUTDIR = ROOT / 'outputs' / 'stage1_quantitative_activation_chain_v164'
CASE_ORDER = (
    'floating_static',
    'translation_x_pos',
    'translation_x_neg',
    'rotation_z_pos',
    'rotation_z_neg',
)


def _load(path: Path):
    return json.loads(path.read_text())


def main() -> None:
    if not SOURCE.exists():
        protocol_args = parse_protocol_args()
        protocol_args.outdir = str(SOURCE.relative_to(ROOT))
        run_protocol_suite(protocol_args)
    chains = []
    for case_name in CASE_ORDER:
        case_dir = SOURCE / case_name
        chains.append(
            build_quantitative_activation_chain_from_traces(
                case_name,
                _load(case_dir / 'sensor_trace.json'),
                _load(case_dir / 'motion_state_trace.json'),
                _load(case_dir / 'readout_trace.json'),
                _load(case_dir / 'interface_network_trace.json'),
            )
        )
    summary = summarize_activation_chains_v164(chains)
    report = {
        'suite': 'stage1_quantitative_activation_chain_v164',
        'source_protocol': str((SOURCE / 'process_calculator_protocol_report.json').relative_to(ROOT)),
        'case_order': list(CASE_ORDER),
        'chains': chains,
        'summary': summary,
    }
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / 'stage1_quantitative_activation_chain_report_v164.json').write_text(json.dumps(report, indent=2, ensure_ascii=False))
    (OUTDIR / 'stage1_quantitative_activation_chain_summary_v164.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    doc = ROOT / 'STAGE1_MAINLINE_IMPLEMENTATION_PROFILE_v164.md'
    doc.write_text(
        '# Stage-1 Mainline Implementation Profile v164\n\n'
        'This profile expands the quantitative activation chain from a narrow probe to the five baseline process stimuli.\n\n'
        '## What this is\n'
        '- Not a new ontology layer\n'
        '- Not an audit-only artifact\n'
        '- A white-box mainline implementation profile for how activation is generated, compressed, and reintroduced along the Stage-1 chain\n\n'
        '## Covered stimuli\n'
        '- floating_static\n'
        '- translation_x_pos\n'
        '- translation_x_neg\n'
        '- rotation_z_pos\n'
        '- rotation_z_neg\n\n'
        '## Summary\n'
        f"- cases_total: {summary['cases_total']}\n"
        f"- coarse_level_preserved_cases: {summary['coarse_level_preserved_cases']}\n"
        f"- coarse_persistence_preserved_cases: {summary['coarse_persistence_preserved_cases']}\n"
        f"- reader_reorganized_cases: {summary['reader_reorganized_cases']}\n"
        f"- body_native_to_reader_boundary: {summary['body_native_to_reader_boundary']}\n"
        f"- location_loss_pattern: {summary['location_loss_pattern']}\n"
    )
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
