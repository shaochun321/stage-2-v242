from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_semantic_standard_registry


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def _trajectory_requirement(history_defined_probe: Dict[str, Any], substrate_timeline: List[Dict[str, Any]]) -> float:
    history_score = float(history_defined_probe.get('history_components', {}).get('history_state_score', 0.0))
    latent = float(history_defined_probe.get('history_components', {}).get('latent_remainder_preload', 0.0))
    shell = float(history_defined_probe.get('history_replay', {}).get('replayed_metrics', {}).get('shell_stress', 0.0))
    traj_masses = [float(row.get('state_information_mass', 0.0)) for row in substrate_timeline]
    mean_mass = sum(traj_masses) / len(traj_masses) if traj_masses else 0.0
    peak_mass = max(traj_masses) if traj_masses else 0.0
    required = max(mean_mass + 0.45 * history_score + 0.35 * latent + 0.15 * shell, peak_mass)
    return round(required, 6)


def build_semantic_standard_candidate(
    stimulus_name: str,
    semantic: Dict[str, Any],
    history_defined_probe: Dict[str, Any],
    description_alignment: Dict[str, Any],
    substrate_timeline: List[Dict[str, Any]],
    meta_neural_system: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_semantic_standard_registry()
    forward_score = float(history_defined_probe['forward_replay']['semantic_reactivation_match_score'])
    history_score = float(history_defined_probe['history_replay']['semantic_reactivation_match_score'])
    gap = round(max(0.0, history_score - forward_score), 6)
    target_label = str(history_defined_probe.get('target_semantic_label', semantic.get('semantic_label', 'unknown')))
    shell_stress = float(history_defined_probe['history_replay']['replayed_metrics'].get('shell_stress', 0.0))
    thresholds = reg['regime_thresholds']

    trajectory_required_mass = _trajectory_requirement(history_defined_probe, substrate_timeline)
    available_capacity = round(float(meta_neural_system.get('total_information_capacity', 0.0)), 6)
    capacity_margin = round(available_capacity - trajectory_required_mass, 6)
    capacity_satisfied = capacity_margin >= float(thresholds.get('trajectory_capacity_margin_min', 0.0))

    history_sensitive = bool(history_defined_probe.get('history_dependence_suspected', False)) or gap >= float(thresholds['history_sensitive_gap_min'])
    full_trajectory_required = history_sensitive or gap >= float(thresholds['full_trajectory_required_gap_min']) or shell_stress >= float(thresholds['complex_sparse_shell_floor'])
    snapshot_shortcut_allowed = (
        gap <= float(thresholds.get('snapshot_shortcut_gap_max', thresholds.get('instant_close_gap_max', 0.08)))
        and not history_sensitive
        and capacity_satisfied
    )

    if full_trajectory_required:
        regime = 'trajectory_governed_unified_full_requirement'
        implication = 'stage-2 should present this state under the unified trajectory-governed standard; snapshot reading is insufficient here'
    elif snapshot_shortcut_allowed:
        regime = 'trajectory_governed_unified_with_snapshot_shortcut'
        implication = 'the unified standard still applies, but snapshot judgement is acceptable as a compute-saving shortcut because trajectory and snapshot readings nearly converge'
    else:
        regime = 'trajectory_governed_unified_review'
        implication = 'keep the unified trajectory-governed standard active and continue review; snapshot shortcut is not yet justified'

    governed_language = description_alignment.get('governed_issue_language', 'unclassified_state')
    edition_policy = reg['edition_change_policy']
    return {
        'version': reg['version'],
        'stimulus_name': stimulus_name,
        'target_semantic_label': target_label,
        'governed_issue_language': governed_language,
        'current_standard': reg['candidate_standard']['current'],
        'candidate_standard': reg['candidate_standard']['candidate'],
        'unified_standard': reg['unified_standard'],
        'edition_change_policy': edition_policy,
        'scores': {
            'forward_score': round(forward_score, 6),
            'history_score': round(history_score, 6),
            'trajectory_gap': gap,
            'trajectory_convergence': round(_clip01(1.0 - gap), 6),
        },
        'trajectory_capacity': {
            'required_mass': trajectory_required_mass,
            'available_mass': available_capacity,
            'capacity_margin': capacity_margin,
            'capacity_satisfied': capacity_satisfied,
            'whole_trajectory_required': full_trajectory_required,
        },
        'snapshot_shortcut': {
            'allowed': bool(snapshot_shortcut_allowed),
            'reason': (
                'trajectory and snapshot readings nearly converge, so shortcutting is acceptable as an optimization only'
                if snapshot_shortcut_allowed
                else 'trajectory reading must remain primary for this case'
            ),
        },
        'regime_assessment': {
            'regime': regime,
            'implication': implication,
            'history_dependence_suspected': bool(history_defined_probe.get('history_dependence_suspected', False)),
            'shell_stress_replayed': round(shell_stress, 6),
        },
        'whole_edition_review': {
            'change_recommended': full_trajectory_required,
            'partial_patch_allowed': bool(edition_policy['partial_patch_allowed']),
            'automatic_adoption_allowed': bool(edition_policy['automatic_adoption_allowed']),
            'status': edition_policy['review_status'],
        },
        'simple_summary': reg['simple_summary'],
    }
