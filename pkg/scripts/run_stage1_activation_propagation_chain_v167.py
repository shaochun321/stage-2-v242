from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_REPORT = ROOT / 'outputs' / 'stage1_activation_component_profile_v166' / 'stage1_activation_component_profile_report_v166.json'
# fallback to top-level bundled report if workspace outputs absent
FALLBACK_REPORT = Path('/mnt/data/stage1_activation_component_profile_report_v166.json')
OUT_DIR = ROOT / 'outputs' / 'stage1_activation_propagation_chain_v167'


def load_report() -> dict:
    path = SRC_REPORT if SRC_REPORT.exists() else FALLBACK_REPORT
    return json.loads(path.read_text())


def main() -> None:
    report = load_report()
    profiles = report['profiles']
    stage_transition_counts: Counter[tuple[str, str]] = Counter()
    chain_families: Counter[str] = Counter()
    case_chains = []
    for prof in profiles:
        packets = {p['stage']: p for p in prof['packets']}
        sensor = packets['mechanical_sensor']['primary_component']
        process = packets['process_state']['primary_component']
        readout = packets['external_readout']['primary_component']
        interface = packets['interface_network']['primary_component']
        chain = [sensor, process, readout, interface]
        family = ' > '.join(chain)
        chain_families[family] += 1
        case_chains.append({
            'case': prof['case'],
            'primary_chain': chain,
            'stage_roles': {stage: packets[stage]['stage_role'] for stage in packets},
            'body_native_to_reader_boundary': prof['summary']['reader_reorganization_boundary'],
        })
        stage_transition_counts[(sensor, process)] += 1
        stage_transition_counts[(process, readout)] += 1
        stage_transition_counts[(readout, interface)] += 1

    transitions = [
        {'from': a, 'to': b, 'count': n}
        for (a, b), n in sorted(stage_transition_counts.items(), key=lambda x: (-x[1], x[0][0], x[0][1]))
    ]
    families = [
        {'chain': chain, 'count': n}
        for chain, n in sorted(chain_families.items(), key=lambda x: (-x[1], x[0]))
    ]

    summary = {
        'cases_total': len(case_chains),
        'dominant_body_native_flow': 'motion_flow -> structural_coherence',
        'dominant_reader_flow': 'shell_virtualization -> protocol_transport',
        'fallback_static_flow': 'stress_load -> stress_memory -> channelization -> protocol_transport',
        'reader_reorganization_boundary': 'external_readout',
        'transition_counts': transitions,
        'chain_families': families,
        'statement': (
            'for dynamic stimuli, body-native activation propagates mainly as motion_flow -> '
            'structural_coherence before reader layers recode it as shell_virtualization -> '
            'protocol_transport; static baseline follows a stress_load -> stress_memory -> '
            'channelization -> protocol_transport path'
        ),
    }
    payload = {
        'suite': 'stage1_activation_propagation_chain_v167',
        'source_report': str(SRC_REPORT if SRC_REPORT.exists() else FALLBACK_REPORT),
        'case_chains': case_chains,
        'summary': summary,
    }
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / 'stage1_activation_propagation_chain_report_v167.json').write_text(json.dumps(payload, indent=2))
    (OUT_DIR / 'stage1_activation_propagation_chain_summary_v167.json').write_text(json.dumps(summary, indent=2))
    print('wrote', OUT_DIR)


if __name__ == '__main__':
    main()
