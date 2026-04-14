from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cell_sphere_core.analysis.quantitative_activation import (
    build_activation_component_profile_from_traces,
    summarize_activation_component_profiles,
)
from scripts.run_process_calculator_protocol import parse_args as parse_protocol_args, run_protocol_suite

SOURCE = ROOT / 'outputs' / 'stage1_activation_protocol_v166'
OUTDIR = ROOT / 'outputs' / 'stage1_activation_component_profile_v166'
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
            build_activation_component_profile_from_traces(
                case_name,
                _load(case_dir / 'sensor_trace.json'),
                _load(case_dir / 'motion_state_trace.json'),
                _load(case_dir / 'readout_trace.json'),
                _load(case_dir / 'interface_network_trace.json'),
            )
        )
    summary = summarize_activation_component_profiles(profiles)
    report = {
        'suite': 'stage1_activation_component_profile_v166',
        'source_protocol': str((SOURCE / 'process_calculator_protocol_report.json').relative_to(ROOT)),
        'case_order': list(CASE_ORDER),
        'profiles': profiles,
        'summary': summary,
    }
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / 'stage1_activation_component_profile_report_v166.json').write_text(json.dumps(report, indent=2, ensure_ascii=False))
    (OUTDIR / 'stage1_activation_component_profile_summary_v166.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False))

    (ROOT / 'STAGE1_ACTIVATION_COMPONENT_PROFILE_v166.md').write_text(
        '# Stage-1 Activation Component Profile v166\n\n'
        'This profile decomposes Stage-1 activation into more body-native subitems before the reader-reorganized boundary.\n\n'
        '## Component groups\n'
        '- mechanical_sensor: stress_load, deformation_load, motion_flow\n'
        '- process_state: stress_memory, motion_flow, structural_coherence\n'
        '- external_readout: channelization, classification_margin, shell_virtualization\n'
        '- interface_network: protocol_transport, propagation_coherence, layer_relocation\n\n'
        '## Main conclusion\n'
        f"- cases_total: {summary['cases_total']}\n"
        f"- sensor_primary_component_counts: {summary['sensor_primary_component_counts']}\n"
        f"- process_primary_component_counts: {summary['process_primary_component_counts']}\n"
        f"- readout_primary_component_counts: {summary['readout_primary_component_counts']}\n"
        f"- interface_primary_component_counts: {summary['interface_primary_component_counts']}\n"
        f"- dominant_body_native_components: {', '.join(summary['dominant_body_native_components'])}\n"
        f"- dominant_reader_components: {', '.join(summary['dominant_reader_components'])}\n"
        f"- chain_statement: {summary['chain_statement']}\n"
    )
    (ROOT / 'OPERATION_GUIDE_v166.md').write_text(
        '# Operation Guide v166\n\n'
        '## What v166 is\n'
        '- A Stage-1 activation component profile\n'
        '- Still mainline-side, not an audit extension\n'
        '- A white-box decomposition of body-native activation candidates versus reader-reorganized components\n\n'
        '## Run\n'
        '```bash\n'
        'PYTHONPATH=src python scripts/run_stage1_activation_component_profile_v166.py\n'
        '```\n\n'
        '## Read first\n'
        '- STAGE1_ACTIVATION_COMPONENT_PROFILE_v166.md\n'
        '- outputs/stage1_activation_component_profile_v166/stage1_activation_component_profile_summary_v166.json\n'
    )
    (ROOT / 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v166.md').write_text(
        '# Decision Log and Route Changes Stage1 v166\n\n'
        '- Continue on the Stage-1 mainline implementation profile path.\n'
        '- Refine activation transport into body-native component groups before the reader boundary.\n'
        '- Treat mechanical_sensor/process_state as body-native leaning decomposition layers.\n'
        '- Treat external_readout/interface_network as reader-reorganized layers.\n'
        '- Use primary component counts to identify which activation subitems dominate by stage.\n'
    )
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
