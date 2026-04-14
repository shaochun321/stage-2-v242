from __future__ import annotations

from typing import Any

from cell_sphere_core.stage2.gate_integration import integrate_gate_for_stimulus
from cell_sphere_core.stage2.object_tags import annotate_gate_result_with_object_tags


def integrate_gate_into_origin_family_report(report: dict[str, Any], gate_report: dict[str, Any]) -> dict[str, Any]:
    gated_scales: dict[str, Any] = {}
    gate_action_counts: dict[str, int] = {}
    held_cases: list[str] = []
    warning_cases: list[str] = []

    for scale_key, scale_data in report.get('scales', {}).items():
        gated_scales[scale_key] = {}
        for seed_key, seed_data in scale_data.items():
            gated_scales[scale_key][seed_key] = {}
            for case_name, case_payload in seed_data.items():
                decision = integrate_gate_for_stimulus(case_name, gate_report)
                gate_action_counts[decision.gate_action] = gate_action_counts.get(decision.gate_action, 0) + 1
                fq_case = f'n{scale_key}/{seed_key}/{case_name}'
                if not decision.allow_stage2_promotion:
                    held_cases.append(fq_case)
                elif decision.require_manual_review:
                    warning_cases.append(fq_case)
                gated_scales[scale_key][seed_key][case_name] = {
                    **case_payload,
                    'origin_gate': annotate_gate_result_with_object_tags(case_name, decision.to_dict()),
                }

    summary = {
        'num_scales': len(gated_scales),
        'num_seed_case_rows': sum(len(seed_data) for scale_data in gated_scales.values() for seed_data in scale_data.values()),
        'gate_action_counts': gate_action_counts,
        'held_cases': held_cases,
        'warning_cases': warning_cases,
    }
    return {
        'suite': 'origin_family_prototype_with_gate_v160',
        'config': report.get('config', {}),
        'source_suite': report.get('suite', 'origin_family_prototype_v156'),
        'scales': gated_scales,
        'summary': summary,
    }
