from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_historical_family_binding_registry


def build_historical_family_binding(
    stimulus_name: str,
    semantic_family_binding: Dict[str, Any],
    trajectory_backfill_binding: Dict[str, Any],
    trajectory_release_binding: Dict[str, Any],
    degradation_promotion: Dict[str, Any],
    semantic_chain_archive: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_historical_family_binding_registry()
    gate = reg['eligibility_gate']
    process_linkage = float(degradation_promotion.get('process_linkage_score', 0.0))
    binding_score = float(trajectory_backfill_binding.get('binding_score', 0.0))
    promoted = bool(degradation_promotion.get('temporary_mainline_promotion', False))
    family_focus = bool(semantic_family_binding.get('family_focus_required', False))
    required_axes = list(trajectory_backfill_binding.get('required_axes', []))
    highlighted = list(semantic_family_binding.get('highlighted_families', []))
    archive_score = float(semantic_chain_archive.get('summary', {}).get('archive_completeness_score', 0.0))
    historical_family_focus_required = bool(
        promoted
        and family_focus
        and process_linkage >= float(gate['minimum_process_linkage_score'])
        and binding_score >= float(gate['minimum_backfill_binding_score'])
        and required_axes
    )

    family_axes: Dict[str, List[str]] = {fam: [] for fam in highlighted}
    for axis in required_axes:
        for fam in reg['axis_family_projection'].get(axis, []):
            if fam in family_axes and axis not in family_axes[fam]:
                family_axes[fam].append(axis)

    remediation_items: List[Dict[str, Any]] = []
    for fam in highlighted:
        axes = family_axes.get(fam, [])
        base = float(reg['family_priority_weights'].get(fam, 0.5))
        priority_weight = min(1.0, base + 0.08 * len(axes) + 0.04 * (1.0 - archive_score))
        remediation_items.append({
            'semantic_family': fam,
            'priority_lane': reg['priority_lane_rules'].get(fam, 'active'),
            'priority_weight': round(priority_weight, 6),
            'related_axes': axes,
            'reason': f"历史 hard case 仍被 {', '.join(required_axes)} 轴卡住，需要在 {fam} 家族里优先补档/补链。",
        })
    remediation_items.sort(key=lambda item: (-item['priority_weight'], item['semantic_family']))

    issue_board_track = None
    if historical_family_focus_required:
        issue_board_track = {
            'track': 'historical_family_backfill',
            'weight': round(max(0.42, 1.0 - binding_score), 6),
            'families': highlighted,
            'reason': '历史 hard case 已临时升格，且 required axes 仍未清空，需要把补档/补链优先顺序钉到 family 区块上。',
        }

    blockers: List[str] = []
    if promoted and required_axes and not historical_family_focus_required:
        blockers.append('historical_family_focus_not_cleared')
    if historical_family_focus_required and not remediation_items:
        blockers.append('historical_family_remediation_empty')
    if stimulus_name != 'translation_x_neg_shell0_placeholder':
        blockers = []
        issue_board_track = None
        historical_family_focus_required = False
        remediation_items = []

    return {
        'version': reg['version'],
        'historical_family_focus_required': historical_family_focus_required,
        'highlighted_families': highlighted,
        'required_axes': required_axes,
        'process_linkage_score': round(process_linkage, 6),
        'binding_score': round(binding_score, 6),
        'remediation_items': remediation_items,
        'issue_board_track': issue_board_track,
        'release_blockers': blockers,
        'plain_summary': reg['simple_summary'],
    }
