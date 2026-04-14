from __future__ import annotations

import random
from collections import Counter
from typing import Any, Dict, List, Tuple

from .registries import load_description_search_registry


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def _perturb(base: Dict[str, float], seed: int, jitter: Dict[str, float]) -> Dict[str, float]:
    rng = random.Random(seed)
    out: Dict[str, float] = {}
    for key, value in base.items():
        span = float(jitter.get(key, 0.0))
        delta = rng.uniform(-span, span)
        candidate = float(value) + delta
        if key in {"transport_coherence", "observability_capture", "information_retention_ratio", "latent_remainder_ratio"}:
            out[key] = _clip01(candidate)
        else:
            out[key] = max(0.0, candidate)
    return out


def _model_affine_transport_shell(sample: Dict[str, float]) -> Tuple[str, str, float]:
    drive = 0.82 * sample.get("translation_strength", 0.0) + 0.35 * sample.get("transport_coherence", 0.0) - 0.58 * sample.get("shell_stress", 0.0) - 0.32 * sample.get("alignment_gap", 0.0)
    if drive >= 0.38 and sample.get("translation_strength", 0.0) >= 0.22 and sample.get("shell_stress", 0.0) < 0.22:
        return "translation_like", "transport-dominant translation", _clip01(0.55 + drive)
    if drive >= 0.16 and sample.get("translation_strength", 0.0) >= 0.20:
        return "translation_like_shell_stressed", "shell-guarded translation", _clip01(0.48 + drive - 0.1 * sample.get("shell_stress", 0.0))
    return "static_like", "weak transport hold", _clip01(0.46 + sample.get("static_strength", 0.0))


def _model_quadratic_shell_barrier(sample: Dict[str, float]) -> Tuple[str, str, float]:
    barrier = sample.get("shell_stress", 0.0) ** 2 + 0.75 * sample.get("alignment_gap", 0.0) + 0.45 * sample.get("latent_remainder_ratio", 0.0)
    motive = sample.get("translation_strength", 0.0) + 0.30 * sample.get("transport_coherence", 0.0)
    if barrier >= 0.22 and motive >= 0.34:
        return "translation_like_shell_stressed", "quadratic shell barrier", _clip01(0.50 + motive - 0.35 * barrier)
    if motive >= 0.42 and sample.get("translation_strength", 0.0) >= 0.22:
        return "translation_like", "translation despite low barrier", _clip01(0.52 + motive - 0.15 * barrier)
    return "static_like", "barrier dominated hold", _clip01(0.44 + sample.get("static_strength", 0.0) - 0.1 * barrier)


def _model_retention_observability_ratio(sample: Dict[str, float]) -> Tuple[str, str, float]:
    ratio = (sample.get("information_retention_ratio", 0.0) * (0.55 + sample.get("observability_capture", 0.0))) / max(0.25, 0.55 + sample.get("latent_remainder_ratio", 0.0) + 0.4 * sample.get("shell_stress", 0.0))
    if sample.get("translation_strength", 0.0) < 0.22 and sample.get("static_strength", 0.0) >= 0.12:
        return "static_like", "retained static hold", _clip01(0.46 + 0.18 * ratio)
    if ratio >= 0.95 and sample.get("translation_strength", 0.0) >= 0.34:
        return "translation_like", "retained and visible translation", _clip01(0.48 + 0.22 * ratio)
    if ratio >= 0.68:
        return "mixed_transition", "partial retention mixed state", _clip01(0.40 + 0.18 * ratio)
    return "static_like", "retention bottleneck hold", _clip01(0.38 + 0.20 * sample.get("static_strength", 0.0))


def _model_anchor_carrier_tension(sample: Dict[str, float]) -> Tuple[str, str, float]:
    tension = abs(sample.get("anchor_potential", 0.0) - sample.get("carrier_density", 0.0)) + 0.55 * sample.get("alignment_gap", 0.0)
    if sample.get("translation_strength", 0.0) < 0.20 and sample.get("static_strength", 0.0) >= 0.14:
        return "static_like", "anchor-supported hold", _clip01(0.44 + 0.20 * sample.get("static_strength", 0.0))
    if tension >= 0.22 and sample.get("shell_stress", 0.0) >= 0.26:
        return "translation_like_shell_stressed", "anchor-carrier tension slip", _clip01(0.46 + 0.30 * sample.get("shell_stress", 0.0))
    if sample.get("translation_strength", 0.0) >= 0.34 and tension < 0.22:
        return "translation_like", "anchor-carrier aligned relay", _clip01(0.50 + 0.2 * sample.get("transport_coherence", 0.0))
    return "mixed_transition", "anchor-carrier mismatch blur", _clip01(0.42 + 0.15 * (1.0 - min(1.0, tension)))


_MODEL_MAP = {
    "affine_transport_shell": _model_affine_transport_shell,
    "quadratic_shell_barrier": _model_quadratic_shell_barrier,
    "retention_observability_ratio": _model_retention_observability_ratio,
    "anchor_carrier_tension": _model_anchor_carrier_tension,
}


def build_description_search(metrics: Dict[str, float], semantic: Dict[str, Any], sidecar_probe: Dict[str, Any], direct_chain: Dict[str, Any]) -> Dict[str, Any]:
    reg = load_description_search_registry()
    drive_signal = sidecar_probe.get("drive_package_probe", {}).get("package", {}).get("physical_signal", {})
    current_label = str(semantic.get("semantic_label", "mixed_transition"))
    replay_label = str(sidecar_probe.get("drive_package_probe", {}).get("replayed_semantic", {}).get("semantic_label", current_label))
    behavior_match = float(sidecar_probe.get("behavior_probe", {}).get("semantic_behavior_match_score", 0.0))
    reactivation_match = float(sidecar_probe.get("drive_package_probe", {}).get("semantic_reactivation_match_score", 0.0))
    base = {
        "translation_strength": float(metrics.get("translation_strength", 0.0)),
        "static_strength": float(metrics.get("static_strength", 0.0)),
        "alignment_gap": float(metrics.get("alignment_gap", 0.0)),
        "shell_stress": float(metrics.get("shell_stress", 0.0)),
        "transport_coherence": float(metrics.get("transport_coherence", 0.0)),
        "classification_margin": float(metrics.get("classification_margin", 0.0)),
        "observability_capture": float(metrics.get("observability_capture", 0.0)),
        "information_retention_ratio": float(metrics.get("information_retention_ratio", 0.0)),
        "latent_remainder_ratio": float(metrics.get("latent_remainder_ratio", 0.0)),
        "anchor_potential": float(drive_signal.get("anchor_potential", 0.0)),
        "carrier_density": float(drive_signal.get("carrier_density", 0.0)),
        "interface_flux": float(drive_signal.get("interface_flux", 0.0)),
        "strain": float(drive_signal.get("strain", 0.0)),
    }
    candidates: List[Dict[str, Any]] = []
    seed_runs: Dict[str, List[Dict[str, Any]]] = {}
    for model in reg["models"]:
        family = model["family"]
        fn = _MODEL_MAP[family]
        labels: List[str] = []
        descriptors: List[str] = []
        strengths: List[float] = []
        rows: List[Dict[str, Any]] = []
        for seed in reg["seeds"]:
            sample = _perturb(base, int(seed), reg["jitter"])
            label, descriptor, strength = fn(sample)
            labels.append(label)
            descriptors.append(descriptor)
            strengths.append(float(strength))
            rows.append({"seed": int(seed), "predicted_label": label, "descriptor": descriptor, "strength": round(float(strength), 6)})
        seed_runs[family] = rows
        label_counter = Counter(labels)
        desc_counter = Counter(descriptors)
        dominant_label, dominant_count = label_counter.most_common(1)[0]
        dominant_descriptor, _ = desc_counter.most_common(1)[0]
        stability = dominant_count / max(1, len(labels))
        current_alignment = label_counter.get(current_label, 0) / max(1, len(labels))
        replay_alignment = label_counter.get(replay_label, 0) / max(1, len(labels))
        if current_label != replay_label:
            mismatch_explanation = replay_alignment if replay_alignment >= current_alignment else max(replay_alignment, 0.55 if "shell" in dominant_descriptor or "tension" in dominant_descriptor else 0.0)
            overall = 0.34 * stability + 0.22 * max(current_alignment, replay_alignment) + 0.24 * mismatch_explanation + 0.10 * (sum(strengths) / max(1, len(strengths))) + 0.05 * behavior_match + 0.05 * reactivation_match
        else:
            mismatch_explanation = current_alignment
            overall = 0.34 * stability + 0.36 * current_alignment + 0.12 * (sum(strengths) / max(1, len(strengths))) + 0.09 * behavior_match + 0.09 * reactivation_match
        candidates.append({
            "model_id": model["id"],
            "family": family,
            "plain_name": model["plain_name"],
            "target_hint": model["target_hint"],
            "dominant_label": dominant_label,
            "dominant_descriptor": dominant_descriptor,
            "stability": round(stability, 6),
            "current_alignment": round(current_alignment, 6),
            "replay_alignment": round(replay_alignment, 6),
            "mismatch_explanation": round(mismatch_explanation, 6),
            "mean_strength": round(sum(strengths) / max(1, len(strengths)), 6),
            "overall_score": round(overall, 6),
        })
    candidates = sorted(candidates, key=lambda row: (-row["overall_score"], -row["stability"], row["model_id"]))
    best = candidates[0]
    disagreement = 1.0 - max(candidate["stability"] for candidate in candidates)
    if current_label != replay_label and best["dominant_label"] != current_label:
        plain = f"当前语义是 {current_label}，但多种子搜索更稳定地把它描述成 {best['dominant_descriptor']}，这更接近重放后的 {replay_label}。"
    else:
        plain = f"多种子搜索当前最稳定的描述是 {best['dominant_descriptor']}，对应 {best['dominant_label']}。"
    return {
        "version": reg["version"],
        "mode": "multi_seed_multi_model_description_search",
        "current_semantic_label": current_label,
        "replayed_semantic_label": replay_label,
        "behavior_match_score": round(behavior_match, 6),
        "reactivation_match_score": round(reactivation_match, 6),
        "best_model": best,
        "model_candidates": candidates,
        "seed_runs": seed_runs,
        "model_family_disagreement": round(disagreement, 6),
        "description_stable": best["stability"] >= float(reg["stability_floor"]),
        "plain_summary": plain,
        "simple_summary": reg["simple_summary"],
    }
