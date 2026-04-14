# Stage-1.5 measurement / overview provenance audit on the fixed v59-stack benchmark

This protocol audits the provenance of the promoted features used by the frozen v59 stack after v60 froze the full `N288 harder` family as a controlled farther-scale benchmark. The code-level provenance conclusions are benchmark-wide; the rebuilt trace/schema check below uses a representative seen+N288 audit sample.

## Provenance rule used in this audit
- `raw`: direct body/sensor/simulator measurements before process-state or readout compression
- `process-derived`: features built from `process_state_trace` or the interface-network/lineage/spectrum/topology/temporal chain before readout
- `readout-derived`: features that transit through `readout_trace` or `interface_trace` built from `readout_trace`

## Benchmark reference carried into this audit
- source benchmark protocol: `stage1_global_overview_farther_scale_n288_harder_full_target_family_v59_stack_consolidated_raw_replay`
- seen overall: `1.000`
- seen translation: `1.000`
- N288 overall: `1.000`
- N288 translation: `1.000`

## Promoted feature provenance summary
- promoted feature count in the audited stack registry: `11`
- readout-derived promoted features: `10`
- process-derived promoted features: `1`
- raw promoted features: `0`

### Feature-by-feature registry
- `overview_translation_energy_peak_abs` — role `translation-vs-nontranslation gate` / layer `gate` / provenance `readout-derived` / not acceptable as clean pre-decision Phi_main input; chain: `readout_trace.translation_channel -> interface_trace.interface_bundles.channels.translation_signal -> global_overview.frame_overview.translation_energy -> global_overview.summarize_overview_from_trace`
- `overview_translation_quad_xx_mean` — role `translation-vs-nontranslation gate` / layer `gate` / provenance `readout-derived` / not acceptable as clean pre-decision Phi_main input; chain: `readout_trace.translation_channel -> interface_trace.interface_bundles.channels.translation_signal -> global_overview.frame_overview.translation_quad_xx -> global_overview.summarize_overview_from_trace`
- `overview_event_energy_peak_abs` — role `translation-vs-nontranslation gate` / layer `gate` / provenance `readout-derived` / not acceptable as clean pre-decision Phi_main input; chain: `readout_trace.onset_channel/recovery_channel -> interface_trace.interface_bundles.channels.fast_event -> global_overview.frame_overview.event_energy -> global_overview.summarize_overview_from_trace`
- `hhd_div_to_curl_peak_abs` — role `translation-vs-nontranslation gate` / layer `gate` / provenance `readout-derived` / not acceptable as clean pre-decision Phi_main input; chain: `readout_trace.translation_channel -> readout_trace.rotation_channel -> interface_trace.bundle translation/rotation channels -> global_overview_hhd_lite.frame_hhd_lite.hhd_div_to_curl`
- `temporal_agg_rotation_mid_to_late_peak_ratio` — role `translation-vs-nontranslation gate` / layer `gate` / provenance `readout-derived` / not acceptable as clean pre-decision Phi_main input; chain: `readout_trace.rotation_channel -> interface_trace.aggregate_channels.rotation -> global_overview.frame_overview.agg_rotation -> global_overview_temporal.summarize_temporal_overview_from_trace`
- `hhd_curl_energy_peak_abs` — role `nontranslation split / separator / guard restore` / layer `nontranslation+separator` / provenance `readout-derived` / not acceptable as clean pre-decision Phi_main input; chain: `readout_trace.rotation_channel -> interface_trace.bundle rotation channels -> global_overview_hhd_lite.frame_hhd_lite.hhd_curl_energy`
- `overview_translation_dipole_x_mean` — role `translation sign readout` / layer `sign` / provenance `readout-derived` / not acceptable as clean pre-decision Phi_main input; chain: `readout_trace.translation_channel -> readout_trace.direction_channels -> interface_trace.bundle polarity/translation channels -> global_overview.frame_overview.translation_dipole_x`
- `hhd_div_x_mean` — role `translation sign readout` / layer `sign` / provenance `readout-derived` / not acceptable as clean pre-decision Phi_main input; chain: `readout_trace.translation_channel -> interface_trace.bundle translation channels -> global_overview_hhd_lite.frame_hhd_lite.hhd_div_x`
- `gate_margin_translation_minus_nontranslation` — role `derived guard metric` / layer `derived-guard-metric` / provenance `readout-derived` / not acceptable as clean pre-decision Phi_main input; chain: `z-scored gate features -> class-center squared distances -> translation_distance - nontranslation_distance`
- `neg_over_pos_sign_ratio` — role `derived negative fallback metric` / layer `derived-sign-metric` / provenance `readout-derived` / not acceptable as clean pre-decision Phi_main input; chain: `z-scored sign features -> sign_distance_neg / sign_distance_pos`
- `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index` — role `positive trace bridge / baseline-support guard / negative trace bridge` / layer `support-trace` / provenance `process-derived` / acceptable pre-decision; chain: `sensor_nodes.jsonl raw node observables -> process_state_trace -> interface_network_trace -> interface_lineage_trace -> interface_spectrum_trace -> interface_topology_trace -> interface_temporal_trace -> summary.interface_temporal_diagnostics`

## Strict Phi_main cleanliness decision
- core feature count: `10`
- support trace feature count: `1`
- core readout-derived count: `10`
- core process-derived count: `0`
- core raw count: `0`
- Phi_main predecision clean: `False`

Interpretation:
- current Phi_main is not provenance-clean because the gate/sign/separator basis is built from readout-derived overview features
- the current N288 closure therefore remains a **controlled benchmark** and should not be narrated as a clean pre-decision observability proof
- the carried support bridges are less problematic: the trace-basis feature used by the positive bridge / baseline-support guard / negative trace bridge is process-derived, not readout-derived

## Numeric feature reservoir already available in current summaries
- representative numeric feature schema size: `1467` unique flattened numeric keys across the rebuilt audit sample
- raw: `155` numeric keys in the representative schema
- config: `45` numeric keys in the representative schema
- process-derived: `1109` numeric keys in the representative schema
- readout-derived: `35` numeric keys in the representative schema

Reading:
- the project already has a large raw/process-derived feature reservoir available offline
- provenance cleanup does **not** require an immediate simulator rewrite before the next candidate-definition audit

## File availability for a raw/process-only next branch
- total audited cases: `40`
- `summary.json` present in `40` / `40` cases
- `sensor_trace.json` present in `40` / `40` cases
- `sensor_nodes.jsonl` present in `40` / `40` cases
- `motion_state_trace.json` present in `40` / `40` cases
- `interface_network_trace.json` present in `40` / `40` cases
- `interface_temporal_trace.json` present in `40` / `40` cases
- `readout_trace.json` present in `40` / `40` cases
- `interface_trace.json` present in `40` / `40` cases

Interpretation:
- the rebuilt representative seen+N288 audit sample already contains the traces needed to define a raw/process-only overview candidate offline
- the next branch can be defined from currently emitted traces before any new simulator redesign is attempted

## Governance decision
- keep the full `N288 harder` result frozen as a controlled farther-scale benchmark
- do **not** promote the current hybrid overview basis to a provenance-clean `Phi_main`
- do **not** let Stage-2 mechanism language outrun this audit
- next authoritative task: define and audit a **raw/process-only overview candidate** on seen scales first, then replay it on the frozen `N288 harder` benchmark
