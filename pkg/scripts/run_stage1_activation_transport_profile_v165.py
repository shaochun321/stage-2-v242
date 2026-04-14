from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cell_sphere_core.analysis.quantitative_activation import (
    build_activation_transport_profile_from_traces,
    summarize_activation_transport_profiles,
)
from scripts.run_process_calculator_protocol import parse_args as parse_protocol_args, run_protocol_suite

SOURCE = ROOT / 'outputs' / 'stage1_activation_protocol_v164'
OUTDIR = ROOT / 'outputs' / 'stage1_activation_transport_profile_v165'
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
    profiles = []
    for case_name in CASE_ORDER:
        case_dir = SOURCE / case_name
        profiles.append(
            build_activation_transport_profile_from_traces(
                case_name,
                _load(case_dir / 'sensor_trace.json'),
                _load(case_dir / 'motion_state_trace.json'),
                _load(case_dir / 'readout_trace.json'),
                _load(case_dir / 'interface_network_trace.json'),
            )
        )
    summary = summarize_activation_transport_profiles(profiles)
    report = {
        'suite': 'stage1_activation_transport_profile_v165',
        'source_protocol': str((SOURCE / 'process_calculator_protocol_report.json').relative_to(ROOT)),
        'case_order': list(CASE_ORDER),
        'profiles': profiles,
        'summary': summary,
    }
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / 'stage1_activation_transport_profile_report_v165.json').write_text(json.dumps(report, indent=2, ensure_ascii=False))
    (OUTDIR / 'stage1_activation_transport_profile_summary_v165.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False))

    (ROOT / 'STAGE1_ACTIVATION_TRANSPORT_PROFILE_v165.md').write_text(
        '# Stage-1 Activation Transport Profile v165\n\n'
        'This profile extends the v164 mainline implementation profile by splitting quantitative activation into more physical transport items.\n\n'
        '## What is tracked\n'
        '- amplitude: peak active deviation over inactive baseline\n'
        '- persistence: fraction of active window above half-peak\n'
        '- support: how broadly activation is distributed at that stage\n'
        '- recovery: how strongly the stage relaxes after deactivation\n'
        '- transport_efficiency: amplitude carried from the previous stage\n\n'
        '## Main conclusion\n'
        f"- cases_total: {summary['cases_total']}\n"
        f"- amplitude_preserved_cases: {summary['amplitude_preserved_cases']}\n"
        f"- persistence_preserved_cases: {summary['persistence_preserved_cases']}\n"
        f"- support_preserved_cases: {summary['support_preserved_cases']}\n"
        f"- reader_reorganized_cases: {summary['reader_reorganized_cases']}\n"
        f"- preserved_items: {', '.join(summary['preserved_items'])}\n"
        f"- lossy_or_rewritten_items: {', '.join(summary['lossy_or_rewritten_items'])}\n"
        f"- chain_statement: {summary['chain_statement']}\n"
    )
    (ROOT / 'OPERATION_GUIDE_v165.md').write_text(
        '# Operation Guide v165\n\n'
        '## What v165 is\n'
        '- A Stage-1 activation transport profile\n'
        '- Not a new ontology layer\n'
        '- Not an audit extension\n'
        '- A mainline white-box probe for what activation items survive along the chain\n\n'
        '## Run\n'
        '```bash\n'
        'PYTHONPATH=src python scripts/run_stage1_activation_transport_profile_v165.py\n'
        '```\n\n'
        '## Read first\n'
        '- STAGE1_ACTIVATION_TRANSPORT_PROFILE_v165.md\n'
        '- outputs/stage1_activation_transport_profile_v165/stage1_activation_transport_profile_summary_v165.json\n'
    )
    docs = ROOT / 'docs'
    docs.mkdir(exist_ok=True)
    (docs / 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v165.md').write_text(
        '# Decision Log and Route Changes Stage1 v165\n\n'
        '- Continue on the mainline implementation profile path, not the audit expansion path.\n'
        '- Refine quantitative activation from coarse packets into transport items: amplitude, persistence, support, recovery, transport_efficiency.\n'
        '- Treat amplitude and persistence as the best current candidates for body-native preserved items.\n'
        '- Treat support and location as compressed/reorganized upstream of external_readout.\n'
    )
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
