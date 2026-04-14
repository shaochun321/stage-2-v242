from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any, Dict, List

from .registries import (
    load_origin_registry,
    load_semantic_chain_archive_registry,
    load_semantic_family_surface_registry,
    load_semantic_registry,
    load_residual_registry,
    load_substrate_registry,
)


def _family_entries() -> Dict[str, List[Dict[str, Any]]]:
    return {
        "T_k": list(load_substrate_registry().get("substrates", [])),
        "O_k": list(load_origin_registry().get("objects", [])),
        "P_k": list(load_semantic_registry().get("programs", [])),
        "R_k": list(load_residual_registry().get("residuals", [])),
    }


def _family_axis(entry: Dict[str, Any], family: str) -> str:
    if family == "T_k":
        return str(entry.get("sampling_face", "unspecified"))
    if family == "O_k":
        return str(entry.get("origin_layer", "unspecified"))
    if family == "P_k":
        return str(entry.get("stage2_receiver", "unspecified"))
    return str(entry.get("symptom_layer", "unspecified"))


def _temporal_requirement(entry: Dict[str, Any], family: str) -> str:
    text = " ".join(str(v) for v in entry.values() if isinstance(v, (str, int, float)))
    lowered = text.lower()
    if any(k in lowered for k in ["history", "cross_slice", "temporal", "trajectory"]):
        return "trajectory-biased"
    if any(k in lowered for k in ["measurement", "static", "snapshot"]):
        return "snapshot-biased"
    return "mixed-or-unspecified"


def _extract_targets(entry: Dict[str, Any]) -> List[str]:
    if "recursive_transfer_targets" in entry:
        return list(entry.get("recursive_transfer_targets", []))
    if "transfer_targets" in entry:
        return list(entry.get("transfer_targets", []))
    return []


def build_semantic_family_surface() -> Dict[str, Any]:
    reg = load_semantic_family_surface_registry()
    archive_reg = load_semantic_chain_archive_registry()
    families = _family_entries()
    family_order = ["T_k", "O_k", "P_k", "R_k"]
    family_index = {name: idx for idx, name in enumerate(family_order)}

    incidence = [[0 for _ in family_order] for _ in family_order]
    axis_rows: List[Dict[str, Any]] = []
    family_counts: Dict[str, int] = {}
    temporal_counts: Dict[str, Counter[str]] = {}
    undercoverage = 0
    alias_blur = 0

    all_ids = {}
    for fam, entries in families.items():
        for entry in entries:
            all_ids[entry["id"]] = fam

    for fam, entries in families.items():
        family_counts[fam] = len(entries)
        axis_counter: Counter[str] = Counter()
        temp_counter: Counter[str] = Counter()
        for entry in entries:
            axis = _family_axis(entry, fam)
            axis_counter[axis] += 1
            temp = _temporal_requirement(entry, fam)
            temp_counter[temp] += 1
            targets = _extract_targets(entry)
            if fam in {"P_k", "R_k"} and not targets:
                undercoverage += 1
            if len(set(targets)) != len(targets):
                alias_blur += 1
            for target in targets:
                target_family = all_ids.get(target)
                if target_family is not None:
                    incidence[family_index[fam]][family_index[target_family]] += 1
        temporal_counts[fam] = temp_counter
        axis_rows.append({
            "semantic_family": fam,
            "axis_counts": dict(axis_counter),
            "temporal_requirement_counts": dict(temp_counter),
        })

    total_entries = max(1, sum(family_counts.values()))
    completeness = max(0.0, 1.0 - (undercoverage + alias_blur) / total_entries)

    return {
        "version": reg["version"],
        "policy": reg,
        "archive_link": archive_reg["version"],
        "family_order": family_order,
        "matrix_primary": {
            "incidence_matrix": incidence,
            "family_counts": family_counts,
            "axis_rows": axis_rows,
        },
        "derived_views": {
            "flow_surface_allowed": False,
            "why": reg["representation_policy"]["why_not_manifold_first"],
        },
        "summary": {
            "archive_completeness_score": round(completeness, 6),
            "undercoverage_count": undercoverage,
            "alias_blur_count": alias_blur,
            "plain_summary": "先用多维矩阵记录 P_k / R_k / O_k / T_k 的家族关系与转移结构；流型/流面只保留为可派生视图，不作为首要母本。",
        },
    }
