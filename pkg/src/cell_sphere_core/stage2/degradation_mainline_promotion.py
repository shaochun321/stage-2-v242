from __future__ import annotations

from typing import Any, Dict

from .registries import load_degradation_promotion_registry


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def build_degradation_mainline_promotion(
    stimulus_name: str,
    info_chain: Dict[str, Any],
    direct_chain: Dict[str, Any],
    trajectory_backfill_binding: Dict[str, Any],
    trajectory_release_binding: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_degradation_promotion_registry()
    rules = reg['promotion_rules']
    required_axes = list(trajectory_backfill_binding.get('required_axes', []))
    uncleared_axes = list(trajectory_backfill_binding.get('uncleared_axes', []))
    release_blockers = list(trajectory_release_binding.get('release_blockers', []))
    process_completeness = float(info_chain.get('completeness', {}).get('process_completeness', 0.0))
    direct_chain_score = float(direct_chain.get('chain_alignment_score', 0.0))
    whole_required = bool(trajectory_release_binding.get('whole_trajectory_required', False))
    mainline_axes = set(rules['mainline_axes'])
    mainline_overlap = sum(1 for axis in required_axes if axis in mainline_axes) / max(1, len(required_axes)) if required_axes else 0.0
    blocker_density = min(1.0, len(release_blockers) / max(1, int(rules['blocker_normalizer'])))
    process_linkage_score = _clip01(0.32 * process_completeness + 0.24 * direct_chain_score + 0.26 * mainline_overlap + 0.18 * (1.0 if whole_required else 0.0))
    mainline_relevance_score = _clip01(0.55 * mainline_overlap + 0.25 * blocker_density + 0.20 * (1.0 if whole_required else 0.0))
    eligible = (
        whole_required
        and bool(required_axes)
        and process_linkage_score >= float(rules['process_linkage_floor'])
        and mainline_relevance_score >= float(rules['mainline_relevance_floor'])
    )
    promoted_track = None
    if eligible:
        promoted_track = {
            'track': 'degradation_issue_temporary_mainline_promotion',
            'reason': '降级线问题与流程主干高度耦合，暂时升格到主问题板，直到 required axes 与 release blockers 清掉。',
            'weight': round(max(0.46, process_linkage_score), 6),
            'open_items': max(1, len(uncleared_axes) or len(release_blockers)),
        }
    return {
        'version': reg['version'],
        'stimulus_name': stimulus_name,
        'temporary_mainline_promotion': eligible,
        'process_linkage_score': round(process_linkage_score, 6),
        'mainline_relevance_score': round(mainline_relevance_score, 6),
        'required_axes': required_axes,
        'uncleared_axes': uncleared_axes,
        'release_blockers': release_blockers,
        'exit_condition': reg['promotion_rules']['exit_condition'],
        'promoted_track': promoted_track,
        'simple_summary': '该降级线问题当前已与流程主干高度相关，暂时升格到主问题板。' if eligible else '该降级线问题暂不升格，继续留在辅助或降级问题线上。',
    }
