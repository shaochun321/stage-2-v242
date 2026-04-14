from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_semantic_family_binding_registry


def build_semantic_family_binding(
    semantic_family_surface: Dict[str, Any],
    semantic_chain_archive: Dict[str, Any],
    trajectory_backfill_binding: Dict[str, Any],
    degradation_promotion: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_semantic_family_binding_registry()
    focus_rules = reg['focus_rules']
    axis_projection = reg['axis_family_projection']
    required_axes = list(trajectory_backfill_binding.get('required_axes', []))
    promoted = bool(degradation_promotion.get('temporary_mainline_promotion', False))
    archive_score = float(semantic_chain_archive.get('summary', {}).get('archive_completeness_score', 0.0))
    surface_score = float(semantic_family_surface.get('summary', {}).get('archive_completeness_score', 0.0))
    undercoverage = int(semantic_family_surface.get('summary', {}).get('undercoverage_count', 0))

    highlighted: List[str] = []
    for axis in required_axes:
        for fam in axis_projection.get(axis, []):
            if fam not in highlighted:
                highlighted.append(fam)

    family_counts = semantic_family_surface.get('matrix_primary', {}).get('family_counts', {})
    rows = []
    for fam in ['T_k', 'O_k', 'P_k', 'R_k']:
        rows.append({
            'semantic_family': fam,
            'active_count': int(family_counts.get(fam, 0)),
            'highlighted': fam in highlighted,
            'attention_weight': round((0.25 if fam in highlighted else 0.0) + (0.08 if promoted and fam in highlighted else 0.0), 6),
        })

    family_focus_required = bool(
        promoted and required_axes and focus_rules['hard_case_requires_issue_board_binding']
    )
    issue_board_track = None
    if family_focus_required:
        issue_board_track = {
            'track': 'semantic_family_binding_focus',
            'reason': 'hard case 已进入主问题板，需要把 required axes 投影回 family 区块，避免档案结构与 backfill 断开。',
            'weight': round(max(0.34, 1.0 - min(surface_score, archive_score)), 6),
            'families': highlighted,
        }

    binding_score = max(0.0, min(1.0, 0.45 * archive_score + 0.35 * surface_score + 0.20 * (1.0 if family_focus_required else 0.6)))
    blockers: List[str] = []
    if archive_score < float(focus_rules['archive_completeness_floor']):
        blockers.append('semantic_chain_archive_below_floor')
    if undercoverage > int(focus_rules['family_undercoverage_issue_threshold']):
        blockers.append('family_surface_undercoverage_open')
    if family_focus_required and not highlighted:
        blockers.append('required_axes_not_projected_to_family_focus')

    return {
        'version': reg['version'],
        'policy': reg,
        'required_axes': required_axes,
        'highlighted_families': highlighted,
        'family_focus_required': family_focus_required,
        'binding_score': round(binding_score, 6),
        'issue_board_track': issue_board_track,
        'release_blockers': blockers,
        'family_rows': rows,
        'plain_summary': reg['simple_summary'],
    }
