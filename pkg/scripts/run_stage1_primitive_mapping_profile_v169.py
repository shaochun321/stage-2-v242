from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cell_sphere_core.analysis.quantitative_activation import (
    build_primitive_mapping_profile_from_traces,
    summarize_primitive_mapping_profiles,
)
from scripts.run_process_calculator_protocol import parse_args as parse_protocol_args, run_protocol_suite

SOURCE = ROOT / 'outputs' / 'stage1_activation_protocol_v169'
OUTDIR = ROOT / 'outputs' / 'stage1_primitive_mapping_profile_v169'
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
            build_primitive_mapping_profile_from_traces(
                case_name,
                _load(case_dir / 'sensor_trace.json'),
                _load(case_dir / 'motion_state_trace.json'),
            )
        )
    summary = summarize_primitive_mapping_profiles(profiles)
    report = {
        'suite': 'stage1_primitive_mapping_profile_v169',
        'source_protocol': str((SOURCE / 'process_calculator_protocol_report.json').relative_to(ROOT)),
        'case_order': list(CASE_ORDER),
        'profiles': profiles,
        'summary': summary,
    }
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / 'stage1_primitive_mapping_profile_report_v169.json').write_text(json.dumps(report, indent=2, ensure_ascii=False))
    (OUTDIR / 'stage1_primitive_mapping_profile_summary_v169.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False))

    strongest_lines = '\n'.join(
        f"- {row['sensor_primitive']} -> {row['process_primitive']} (weight={row['weight']})"
        for row in summary['strongest_sensor_to_process_links']
    )
    (ROOT / 'STAGE1_PRIMITIVE_MAPPING_PROFILE_v169.md').write_text(
        '# Stage-1 Primitive Mapping Profile v169\n\n'
        'This profile estimates how sensor-side body-native primitives flow into process-side primitives.\n\n'
        '## What v169 is\n'
        '- still mainline-side, not an audit extension\n'
        '- a primitive-to-primitive mapping estimate\n'
        '- a bridge between body-native subcomponents and process primitives\n\n'
        '## Main summary\n'
        f"- cases_total: {summary['cases_total']}\n"
        f"- statement: {summary['statement']}\n\n"
        '## Strongest sensor -> process links\n'
        f"{strongest_lines}\n"
    )
    (ROOT / 'OPERATION_GUIDE_v169.md').write_text(
        '# Operation Guide v169\n\n'
        '## What v169 is\n'
        '- A Stage-1 primitive mapping profile\n'
        '- Still mainline-side, not an audit extension\n'
        '- Estimates how sensor primitives map into process primitives\n\n'
        '## Run\n'
        '```bash\n'
        'PYTHONPATH=src python scripts/run_stage1_primitive_mapping_profile_v169.py\n'
        '```\n\n'
        '## Read first\n'
        '- STAGE1_PRIMITIVE_MAPPING_PROFILE_v169.md\n'
        '- outputs/stage1_primitive_mapping_profile_v169/stage1_primitive_mapping_profile_summary_v169.json\n'
    )
    (ROOT / 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v169.md').write_text(
        '# Decision Log and Route Changes Stage1 v169\n\n'
        '- Continue on the Stage-1 mainline implementation profile path.\n'
        '- Move from body-native subcomponents toward primitive-to-primitive mapping.\n'
        '- Estimate how sensor primitives (force/deformation/motion) feed process primitives (force/motion/mode contrast/confidence).\n'
        '- Keep this work on the mainline implementation profile side, not audit expansion.\n'
    )
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
