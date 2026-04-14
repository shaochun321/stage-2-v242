from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any
import json


@dataclass(frozen=True)
class OriginGateDecision:
    scale: int
    seed: str
    case: str
    classification: str
    severity_score: float
    gate_action: str
    allow_stage2_promotion: bool
    require_placeholder_ledger: bool
    require_manual_review: bool
    recommended_placeholder_key: str | None
    rationale: str

    def to_dict(self) -> dict[str, Any]:
        return {
            'scale': int(self.scale),
            'seed': self.seed,
            'case': self.case,
            'classification': self.classification,
            'severity_score': float(self.severity_score),
            'gate_action': self.gate_action,
            'allow_stage2_promotion': bool(self.allow_stage2_promotion),
            'require_placeholder_ledger': bool(self.require_placeholder_ledger),
            'require_manual_review': bool(self.require_manual_review),
            'recommended_placeholder_key': self.recommended_placeholder_key,
            'rationale': self.rationale,
        }


DEFAULT_PLACEHOLDER_KEY = 'origin_induced_representation_rewrite_placeholder'


def load_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding='utf-8'))


def decide_origin_gate_action(row: dict[str, Any]) -> OriginGateDecision:
    classification = str(row['classification'])
    severity = float(row.get('severity_score', 0.0))
    scale = int(row['scale'])
    seed = str(row['seed'])
    case = str(row['case'])
    base_rationale = str(row.get('rationale', '')).strip()

    if classification == 'stable_under_origin_change':
        if severity < 0.30:
            action = 'allow_stage2_promotion'
            allow = True
            ledger = False
            review = False
            placeholder = None
            extra = 'origin switch remains stable enough that stage-2 promotion may proceed without an additional gate hold'
        else:
            action = 'allow_with_origin_warning'
            allow = True
            ledger = False
            review = True
            placeholder = None
            extra = 'origin switch remains broadly stable, but severity warrants a human review note before relying on the result'
    elif classification == 'representation_rewrite_dominant':
        if severity >= 0.60:
            action = 'ledger_only_hold_promotion'
            allow = False
            ledger = True
            review = False
            placeholder = DEFAULT_PLACEHOLDER_KEY
            extra = 'upper representation rewrites under the origin switch while the origin family remains stable, so stage-2 promotion must be held and the event logged as an origin-induced rewrite boundary'
        else:
            action = 'allow_with_origin_warning'
            allow = True
            ledger = False
            review = True
            placeholder = None
            extra = 'representation changes are noticeable but not strong enough to force an automatic promotion hold'
    elif classification == 'center_family_drift_dominant':
        action = 'block_origin_rebind_and_require_review'
        allow = False
        ledger = True
        review = True
        placeholder = 'origin_family_drift_placeholder'
        extra = 'the origin family itself moves enough to make the comparison unreliable, so promotion is blocked until the center-family drift is explained'
    elif classification == 'mixed_center_drift_and_representation_rewrite':
        action = 'block_and_ledger_review'
        allow = False
        ledger = True
        review = True
        placeholder = 'origin_mixed_drift_and_rewrite_placeholder'
        extra = 'both center-family drift and representation rewrite appear, so the case must be blocked from promotion and recorded for review'
    else:
        action = 'manual_review_unknown_classification'
        allow = False
        ledger = True
        review = True
        placeholder = DEFAULT_PLACEHOLDER_KEY
        extra = 'the classification is unknown to the current gate policy, so the safe fallback is to block promotion and require review'

    rationale = extra if not base_rationale else f'{base_rationale}; {extra}'
    return OriginGateDecision(
        scale=scale,
        seed=seed,
        case=case,
        classification=classification,
        severity_score=severity,
        gate_action=action,
        allow_stage2_promotion=allow,
        require_placeholder_ledger=ledger,
        require_manual_review=review,
        recommended_placeholder_key=placeholder,
        rationale=rationale,
    )


def apply_origin_gate(report: dict[str, Any]) -> dict[str, Any]:
    rows = [decide_origin_gate_action(row).to_dict() for row in report.get('rows', [])]
    action_counts: dict[str, int] = {}
    allow_count = 0
    ledger_count = 0
    review_count = 0
    max_row = None
    for row in rows:
        action_counts[row['gate_action']] = action_counts.get(row['gate_action'], 0) + 1
        allow_count += int(row['allow_stage2_promotion'])
        ledger_count += int(row['require_placeholder_ledger'])
        review_count += int(row['require_manual_review'])
        if max_row is None or float(row['severity_score']) > float(max_row['severity_score']):
            max_row = row
    summary = {
        'num_rows': len(rows),
        'gate_action_counts': action_counts,
        'allow_stage2_promotion_count': allow_count,
        'require_placeholder_ledger_count': ledger_count,
        'require_manual_review_count': review_count,
        'max_severity_gate_case': max_row,
    }
    return {'rows': rows, 'summary': summary}
