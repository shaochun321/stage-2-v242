from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

PROVENANCE_RAW = "raw"
PROVENANCE_PROCESS = "process-derived"
PROVENANCE_READOUT = "readout-derived"
PROVENANCE_CONFIG = "config"
PROVENANCE_UNKNOWN = "unknown"


@dataclass(frozen=True)
class PromotedFeatureProvenance:
    name: str
    role: str
    stack_layer: str
    provenance: str
    acceptable_predecision: bool
    source_chain: list[str]
    immediate_builder: str
    notes: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


SUMMARY_SECTION_PROVENANCE: dict[str, str] = {
    "final_metrics": PROVENANCE_RAW,
    "local_proxy_diagnostics": PROVENANCE_RAW,
    "equilibrium_diagnostics": PROVENANCE_RAW,
    "homeostasis_diagnostics": PROVENANCE_RAW,
    "sensor_diagnostics": PROVENANCE_RAW,
    "simulator_status": PROVENANCE_RAW,
    "tissue_reference": PROVENANCE_RAW,
    "material_profile": PROVENANCE_RAW,
    "settling_schedule": PROVENANCE_RAW,
    "settle_controller_diagnostics": PROVENANCE_RAW,
    "current_volume": PROVENANCE_RAW,
    "pressure_delta_ratio": PROVENANCE_RAW,
    "pressure_rate_ratio": PROVENANCE_RAW,
    "near_sphere_score": PROVENANCE_RAW,
    "surface_cell_ratio": PROVENANCE_RAW,
    "num_cells": PROVENANCE_RAW,
    "num_edges": PROVENANCE_RAW,
    "packing_fraction": PROVENANCE_RAW,
    "target_radius": PROVENANCE_RAW,
    "target_volume": PROVENANCE_RAW,
    "homeostasis_config": PROVENANCE_CONFIG,
    "tissue_config": PROVENANCE_CONFIG,
    "sensor_config": PROVENANCE_CONFIG,
    "process_state_diagnostics": PROVENANCE_PROCESS,
    "state_memory_diagnostics": PROVENANCE_PROCESS,
    "interface_network_diagnostics": PROVENANCE_PROCESS,
    "interface_lineage_diagnostics": PROVENANCE_PROCESS,
    "interface_spectrum_diagnostics": PROVENANCE_PROCESS,
    "interface_topology_diagnostics": PROVENANCE_PROCESS,
    "interface_temporal_diagnostics": PROVENANCE_PROCESS,
    "channel_hypergraph_diagnostics": PROVENANCE_PROCESS,
    "channel_motif_diagnostics": PROVENANCE_PROCESS,
    "external_readout_diagnostics": PROVENANCE_READOUT,
    "mirror_interface_diagnostics": PROVENANCE_READOUT,
}


PROMOTED_STACK_FEATURES: list[PromotedFeatureProvenance] = [
    PromotedFeatureProvenance(
        name="overview_translation_energy_peak_abs",
        role="translation-vs-nontranslation gate",
        stack_layer="gate",
        provenance=PROVENANCE_READOUT,
        acceptable_predecision=False,
        source_chain=[
            "readout_trace.translation_channel",
            "interface_trace.interface_bundles.channels.translation_signal",
            "global_overview.frame_overview.translation_energy",
            "global_overview.summarize_overview_from_trace",
        ],
        immediate_builder="extract_hybrid_overview_features -> extract_overview_features",
        notes="The bundle translation channel is constructed in build_mirror_interface_trace from both process_state_trace and readout_trace.",
    ),
    PromotedFeatureProvenance(
        name="overview_translation_quad_xx_mean",
        role="translation-vs-nontranslation gate",
        stack_layer="gate",
        provenance=PROVENANCE_READOUT,
        acceptable_predecision=False,
        source_chain=[
            "readout_trace.translation_channel",
            "interface_trace.interface_bundles.channels.translation_signal",
            "global_overview.frame_overview.translation_quad_xx",
            "global_overview.summarize_overview_from_trace",
        ],
        immediate_builder="extract_hybrid_overview_features -> extract_overview_features",
        notes="Quadrupole summary is computed from interface bundle translation channels inside interface_trace.",
    ),
    PromotedFeatureProvenance(
        name="overview_event_energy_peak_abs",
        role="translation-vs-nontranslation gate",
        stack_layer="gate",
        provenance=PROVENANCE_READOUT,
        acceptable_predecision=False,
        source_chain=[
            "readout_trace.onset_channel/recovery_channel",
            "interface_trace.interface_bundles.channels.fast_event",
            "global_overview.frame_overview.event_energy",
            "global_overview.summarize_overview_from_trace",
        ],
        immediate_builder="extract_hybrid_overview_features -> extract_overview_features",
        notes="Fast-event bundle channels mix readout onset/recovery with process-state deltas.",
    ),
    PromotedFeatureProvenance(
        name="hhd_div_to_curl_peak_abs",
        role="translation-vs-nontranslation gate",
        stack_layer="gate",
        provenance=PROVENANCE_READOUT,
        acceptable_predecision=False,
        source_chain=[
            "readout_trace.translation_channel",
            "readout_trace.rotation_channel",
            "interface_trace.bundle translation/rotation channels",
            "global_overview_hhd_lite.frame_hhd_lite.hhd_div_to_curl",
        ],
        immediate_builder="extract_hybrid_overview_features -> extract_hhd_lite_features",
        notes="The HHD-lite proxy is computed from interface_trace bundle channels, so it inherits readout contamination transitively.",
    ),
    PromotedFeatureProvenance(
        name="temporal_agg_rotation_mid_to_late_peak_ratio",
        role="translation-vs-nontranslation gate",
        stack_layer="gate",
        provenance=PROVENANCE_READOUT,
        acceptable_predecision=False,
        source_chain=[
            "readout_trace.rotation_channel",
            "interface_trace.aggregate_channels.rotation",
            "global_overview.frame_overview.agg_rotation",
            "global_overview_temporal.summarize_temporal_overview_from_trace",
        ],
        immediate_builder="extract_temporal_overview_features",
        notes="Temporal overview still reads frame_overview on interface_trace, so the timing supplement is also readout-derived.",
    ),
    PromotedFeatureProvenance(
        name="hhd_curl_energy_peak_abs",
        role="nontranslation split / separator / guard restore",
        stack_layer="nontranslation+separator",
        provenance=PROVENANCE_READOUT,
        acceptable_predecision=False,
        source_chain=[
            "readout_trace.rotation_channel",
            "interface_trace.bundle rotation channels",
            "global_overview_hhd_lite.frame_hhd_lite.hhd_curl_energy",
        ],
        immediate_builder="extract_hybrid_overview_features -> extract_hhd_lite_features",
        notes="Used both as the nontranslation key and as the fixed separator/restore signal; still sourced from interface_trace.",
    ),
    PromotedFeatureProvenance(
        name="overview_translation_dipole_x_mean",
        role="translation sign readout",
        stack_layer="sign",
        provenance=PROVENANCE_READOUT,
        acceptable_predecision=False,
        source_chain=[
            "readout_trace.translation_channel",
            "readout_trace.direction_channels",
            "interface_trace.bundle polarity/translation channels",
            "global_overview.frame_overview.translation_dipole_x",
        ],
        immediate_builder="extract_hybrid_overview_features -> extract_overview_features",
        notes="Sign geometry is currently measured through interface bundles that already incorporate readout-side direction channels.",
    ),
    PromotedFeatureProvenance(
        name="hhd_div_x_mean",
        role="translation sign readout",
        stack_layer="sign",
        provenance=PROVENANCE_READOUT,
        acceptable_predecision=False,
        source_chain=[
            "readout_trace.translation_channel",
            "interface_trace.bundle translation channels",
            "global_overview_hhd_lite.frame_hhd_lite.hhd_div_x",
        ],
        immediate_builder="extract_hybrid_overview_features -> extract_hhd_lite_features",
        notes="The sign-space HHD div axis is computed downstream of interface_trace bundle channels.",
    ),
    PromotedFeatureProvenance(
        name="gate_margin_translation_minus_nontranslation",
        role="derived guard metric",
        stack_layer="derived-guard-metric",
        provenance=PROVENANCE_READOUT,
        acceptable_predecision=False,
        source_chain=[
            "z-scored gate features",
            "class-center squared distances",
            "translation_distance - nontranslation_distance",
        ],
        immediate_builder="analysis-row derived metric",
        notes="This margin is a derived score over contaminated gate features, so it is contaminated even though it is not a directly stored field.",
    ),
    PromotedFeatureProvenance(
        name="neg_over_pos_sign_ratio",
        role="derived negative fallback metric",
        stack_layer="derived-sign-metric",
        provenance=PROVENANCE_READOUT,
        acceptable_predecision=False,
        source_chain=[
            "z-scored sign features",
            "sign_distance_neg / sign_distance_pos",
        ],
        immediate_builder="analysis-row derived metric",
        notes="The fallback ratio inherits sign-space contamination because it is computed from readout-derived sign coordinates.",
    ),
    PromotedFeatureProvenance(
        name="interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index",
        role="positive trace bridge / baseline-support guard / negative trace bridge",
        stack_layer="support-trace",
        provenance=PROVENANCE_PROCESS,
        acceptable_predecision=True,
        source_chain=[
            "sensor_nodes.jsonl raw node observables",
            "process_state_trace",
            "interface_network_trace",
            "interface_lineage_trace",
            "interface_spectrum_trace",
            "interface_topology_trace",
            "interface_temporal_trace",
            "summary.interface_temporal_diagnostics",
        ],
        immediate_builder="summary flatten on interface_temporal_diagnostics",
        notes="This support trace is downstream of process-state summarization but does not transit through readout_trace or interface_trace.",
    ),
]


def section_provenance_from_feature_name(name: str) -> str:
    head = name.split(".", 1)[0].split("[", 1)[0]
    return SUMMARY_SECTION_PROVENANCE.get(head, PROVENANCE_UNKNOWN)


def promoted_feature_summary() -> dict[str, Any]:
    counts: dict[str, int] = {}
    accept = {"acceptable_predecision": 0, "not_acceptable_predecision": 0}
    for entry in PROMOTED_STACK_FEATURES:
        counts[entry.provenance] = counts.get(entry.provenance, 0) + 1
        accept["acceptable_predecision" if entry.acceptable_predecision else "not_acceptable_predecision"] += 1
    return {
        "counts_by_provenance": counts,
        "predecision_acceptability": accept,
        "entries": [entry.to_dict() for entry in PROMOTED_STACK_FEATURES],
    }
