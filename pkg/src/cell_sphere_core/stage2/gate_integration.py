from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from cell_sphere_core.stage2.object_tags import annotate_gate_result_with_object_tags


_ACTION_PRIORITY = {
    'allow_stage2_promotion': 0,
    'allow_with_origin_warning': 1,
    'ledger_only_hold_promotion': 2,
    'block_origin_rebind_and_require_review': 3,
    'block_and_ledger_review': 4,
    'manual_review_unknown_classification': 5,
}


@dataclass(frozen=True)
class IntegratedGateDecision:
    stimulus_name: str
    mapped_case: str
    gate_action: str
    allow_stage2_promotion: bool
    require_placeholder_ledger: bool
    require_manual_review: bool
    recommended_placeholder_key: str | None
    provenance: str
    supporting_rows: list[dict[str, Any]]

    def to_dict(self) -> dict[str, Any]:
        return {
            'stimulus_name': self.stimulus_name,
            'mapped_case': self.mapped_case,
            'gate_action': self.gate_action,
            'allow_stage2_promotion': self.allow_stage2_promotion,
            'require_placeholder_ledger': self.require_placeholder_ledger,
            'require_manual_review': self.require_manual_review,
            'recommended_placeholder_key': self.recommended_placeholder_key,
            'provenance': self.provenance,
            'supporting_rows': self.supporting_rows,
        }


def normalize_stage2_stimulus_to_case(stimulus_name: str) -> str:
    if stimulus_name.startswith('translation_x_neg'):
        return 'translation_x_neg'
    if stimulus_name.startswith('translation_x_pos'):
        return 'translation_x_pos'
    return stimulus_name


def _worst_row(rows: list[dict[str, Any]]) -> dict[str, Any]:
    return max(
        rows,
        key=lambda row: (
            _ACTION_PRIORITY.get(str(row.get('gate_action', 'manual_review_unknown_classification')), 99),
            float(row.get('severity_score', 0.0)),
        ),
    )


def build_case_gate_index(gate_report: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    idx: dict[str, list[dict[str, Any]]] = {}
    for row in gate_report.get('rows', []):
        case = str(row.get('case', 'unknown'))
        idx.setdefault(case, []).append(row)
    return idx


def integrate_gate_for_stimulus(stimulus_name: str, gate_report: dict[str, Any]) -> IntegratedGateDecision:
    mapped_case = normalize_stage2_stimulus_to_case(stimulus_name)
    idx = build_case_gate_index(gate_report)
    rows = idx.get(mapped_case, [])
    if not rows:
        return IntegratedGateDecision(
            stimulus_name=stimulus_name,
            mapped_case=mapped_case,
            gate_action='allow_stage2_promotion',
            allow_stage2_promotion=True,
            require_placeholder_ledger=False,
            require_manual_review=False,
            recommended_placeholder_key=None,
            provenance='no_case_specific_origin_gate_rows_found',
            supporting_rows=[],
        )
    worst = _worst_row(rows)
    return IntegratedGateDecision(
        stimulus_name=stimulus_name,
        mapped_case=mapped_case,
        gate_action=str(worst['gate_action']),
        allow_stage2_promotion=bool(worst['allow_stage2_promotion']),
        require_placeholder_ledger=bool(worst['require_placeholder_ledger']),
        require_manual_review=bool(worst['require_manual_review']),
        recommended_placeholder_key=worst.get('recommended_placeholder_key'),
        provenance='worst_case_case_mapped_origin_gate',
        supporting_rows=rows,
    )


def integrate_gate_into_stage2_results(results: dict[str, Any], gate_report: dict[str, Any]) -> dict[str, Any]:
    gated_results: dict[str, Any] = {}
    counts: dict[str, int] = {}
    hold_list: list[str] = []
    warning_list: list[str] = []
    for stimulus_name, payload in results.items():
        decision = integrate_gate_for_stimulus(stimulus_name, gate_report)
        gated_results[stimulus_name] = {
            **payload,
            'origin_gate': annotate_gate_result_with_object_tags(stimulus_name, decision.to_dict()),
        }
        counts[decision.gate_action] = counts.get(decision.gate_action, 0) + 1
        if not decision.allow_stage2_promotion:
            hold_list.append(stimulus_name)
        elif decision.require_manual_review:
            warning_list.append(stimulus_name)
    summary = {
        'num_stimuli': len(results),
        'gate_action_counts': counts,
        'held_stimuli': hold_list,
        'warning_stimuli': warning_list,
    }
    return {'results': gated_results, 'summary': summary}
