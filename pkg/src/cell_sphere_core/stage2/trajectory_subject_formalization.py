from __future__ import annotations

from typing import Any, Dict

from .registries import load_trajectory_subject_formalization_registry


def build_trajectory_subject_formalization(trajectory_subject_record: Dict[str, Any], info_chain_alignment: Dict[str, Any], semantic_chain_archive: Dict[str, Any]) -> Dict[str, Any]:
    reg = load_trajectory_subject_formalization_registry()
    policy = reg["formalization_policy"]
    subject_clarity = float(trajectory_subject_record.get("assessment", {}).get("subject_clarity", 0.0))
    ceiling = float(policy.get("preformalization_subject_clarity_ceiling", 0.72))
    effective_clarity = min(subject_clarity, ceiling)
    alignment_score = float(info_chain_alignment.get("alignment_score", 0.0))
    archive_score = float(semantic_chain_archive.get("summary", {}).get("archive_completeness_score", 1.0))
    formalization_gap = round(max(0.0, 1.0 - (0.45 * effective_clarity + 0.35 * alignment_score + 0.20 * archive_score)), 6)
    bounded = subject_clarity > ceiling
    status = "preformalization-bounded" if not policy.get("strict_differential_geometric_correspondence_introduced", False) else "formalized"
    return {
        "version": reg["version"],
        "formalization_policy": policy,
        "assessment": {
            "raw_subject_clarity": round(subject_clarity, 6),
            "effective_subject_clarity": round(effective_clarity, 6),
            "subject_clarity_ceiling": ceiling,
            "bounded_by_preformalization": bounded,
            "formalization_gap": formalization_gap,
            "status": status,
        },
        "governance": reg["governance"],
        "simple_summary": reg["simple_summary"],
    }
