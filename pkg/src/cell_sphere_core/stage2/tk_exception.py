from __future__ import annotations

from typing import Any, Dict


def build_tk_exception_policy() -> Dict[str, Any]:
    return {
        'policy_version': 'v203',
        'upper_layers_status': 'frozen_above_tk',
        'allowed_axes': ['T_k', 'O_k', 'P_k', 'R_k'],
        'default_mode': 'no_new_formal_layer_above_tk',
        'tk_extension_mode': 'exception_only',
        'tk_exception_storage': 'independent_small_database',
        'meta_neural_mode': 'allowed_within_stage2_as_implementation_detail',
        'notes': [
            'T_k development is constrained to substrate trace, transfer accounting, and cautious exception handling.',
            'Future theory-driven development above T_k remains preparation only and is not admitted as a new formal project layer.',
            'Stage-2 meta-neural work may continue while T_k is exception-routed or locally frozen because it is treated as implementation within T_k/O_k/P_k/R_k, not a new conceptual layer.',
            'When exception pressure rises, T_k can be frozen without freezing O_k/P_k/R_k progression.',
        ],
    }



def assess_tk_exception(metrics: Dict[str, float]) -> Dict[str, Any]:
    record_gap = float(metrics.get('substrate_record_gap', 0.0))
    latent_remainder = float(metrics.get('latent_remainder_ratio', 0.0))
    retention = float(metrics.get('information_retention_ratio', 1.0))
    temporal_continuity = float(metrics.get('temporal_continuity', 1.0))
    observability = float(metrics.get('observability_capture', 1.0))

    exception_pressure = round(
        max(
            0.0,
            0.34 * record_gap
            + 0.30 * latent_remainder
            + 0.20 * max(0.0, 0.76 - retention)
            + 0.10 * max(0.0, 0.86 - temporal_continuity)
            + 0.06 * max(0.0, 0.34 - observability),
        ),
        6,
    )

    if exception_pressure >= 0.42:
        status = 'freeze_recommended'
        handling = 'freeze_tk_and_route_to_db'
        tag = 'TK_EXC_HARD'
    elif exception_pressure >= 0.24:
        status = 'exception_watch'
        handling = 'db_only_and_parallel_repair'
        tag = 'TK_EXC_SOFT'
    else:
        status = 'nominal'
        handling = 'normal_tk_tracking'
        tag = 'TK_NOMINAL'

    return {
        'exception_tag': tag,
        'exception_pressure': exception_pressure,
        'status': status,
        'handling': handling,
        'freeze_recommended': status == 'freeze_recommended',
        'db_route_required': status != 'nominal',
    }
