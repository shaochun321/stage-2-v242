from __future__ import annotations

from typing import Any, Dict, List

from .registries import load_trajectory_subject_registry


def _avg(values: List[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def build_trajectory_subject_record(
    stimulus_name: str,
    observed_metrics: Dict[str, float],
    substrate_timeline: List[Dict[str, Any]],
    substrate_transition_trace: List[Dict[str, Any]],
    info_chain_alignment: Dict[str, Any],
    semantic_standard_candidate: Dict[str, Any],
    trajectory_binding: Dict[str, Any],
    semantic_chain_archive: Dict[str, Any],
    semantic_family_surface: Dict[str, Any],
) -> Dict[str, Any]:
    reg = load_trajectory_subject_registry()
    masses = [float(row.get('state_information_mass', 0.0)) for row in substrate_timeline]
    energy = [float(row.get('energy_mass', 0.0)) for row in substrate_timeline]
    continuity = [float(row.get('temporal_continuity', 1.0)) for row in substrate_timeline]
    carryover = [float(row.get('carried_information_mass', 0.0)) for row in substrate_transition_trace]
    measurement = [float(row.get('measurement_capture', 0.0)) for row in substrate_timeline]
    observability = [float(row.get('observability_capture', 0.0)) for row in substrate_timeline]

    total_information_mass = round(sum(masses), 6)
    peak_information_mass = round(max(masses) if masses else 0.0, 6)
    total_energy_mass = round(sum(energy), 6)
    carryover_mass = round(sum(carryover), 6)
    mean_continuity = round(_avg(continuity), 6)
    mean_measurement = round(_avg(measurement), 6)
    mean_observability = round(_avg(observability), 6)

    archive_score = float(semantic_chain_archive.get('summary', {}).get('archive_completeness_score', 1.0))
    family_score = float(semantic_family_surface.get('summary', {}).get('archive_completeness_score', 1.0))
    alignment_score = float(info_chain_alignment.get('alignment_score', 1.0))
    trajectory_gap = float(semantic_standard_candidate.get('scores', {}).get('trajectory_gap', 0.0))
    subject_clarity = round(max(0.0, min(1.0, 0.22 * mean_continuity + 0.18 * mean_measurement + 0.18 * mean_observability + 0.18 * alignment_score + 0.12 * archive_score + 0.12 * family_score)), 6)
    overlay_reification_risk = round(max(0.0, min(1.0, 0.55 * trajectory_gap + 0.25 * max(0.0, 0.6 - alignment_score) + 0.2 * max(0.0, 0.75 - mean_observability))), 6)
    protocol_embedding_score = round(max(0.0, min(1.0, 0.45 * alignment_score + 0.25 * mean_measurement + 0.2 * mean_observability + 0.1 * archive_score)), 6)

    whole_trajectory_primary = True
    snapshot_shortcut_allowed = bool(semantic_standard_candidate.get('snapshot_shortcut', {}).get('allowed', False))
    whole_trajectory_required = bool(semantic_standard_candidate.get('trajectory_capacity', {}).get('whole_trajectory_required', True))
    subject_binding_ready = bool(trajectory_binding.get('whole_trajectory_bound', False)) if 'whole_trajectory_bound' in trajectory_binding else float(trajectory_binding.get('trajectory_binding_score', 0.0)) >= 0.72

    if whole_trajectory_required:
        regime = 'whole_trajectory_primary'
        plain = '这个 case 必须优先记录整轨能量-信息主体，语义/符号只能作为嵌入其上的协议层来读。'
    elif snapshot_shortcut_allowed:
        regime = 'whole_trajectory_primary_with_snapshot_shortcut'
        plain = '主体仍然是整轨，只是当前 case 的瞬时读和整轨读足够接近，所以可临时走快路径。'
    else:
        regime = 'whole_trajectory_primary_review'
        plain = '主体仍然应按整轨记录，但当前 case 还需要继续观察其快路径是否可靠。'

    return {
        'version': reg['version'],
        'stimulus_name': stimulus_name,
        'subject_policy': reg['subject_policy'],
        'governance': reg['governance'],
        'subject_axes': {
            'total_energy_mass': total_energy_mass,
            'total_information_mass': total_information_mass,
            'peak_information_mass': peak_information_mass,
            'carryover_mass': carryover_mass,
            'mean_temporal_continuity': mean_continuity,
            'mean_measurement_capture': mean_measurement,
            'mean_observability_capture': mean_observability,
            'protocol_embedding_score': protocol_embedding_score,
        },
        'assessment': {
            'subject_clarity': subject_clarity,
            'overlay_reification_risk': overlay_reification_risk,
            'whole_trajectory_primary': whole_trajectory_primary,
            'whole_trajectory_required': whole_trajectory_required,
            'snapshot_shortcut_allowed': snapshot_shortcut_allowed,
            'subject_binding_ready': subject_binding_ready,
            'regime': regime,
        },
        'plain_summary': plain,
    }
