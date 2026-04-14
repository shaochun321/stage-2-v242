# Stage-1 farther-scale N224 richer temporal / trace gate-basis study

This study keeps the overview-first mainline, the bidirectional rotation separator, and the negative sign-aware fallback unchanged. It asks whether the remaining `translation_x_pos_late_balanced` farther-scale residual is better understood as a missing temporal/trace projection than as a missing mirrored sign patch.

## Selection discipline
- keep the overview-first mainline unchanged
- keep the bidirectional rotation separator unchanged
- keep the negative sign-aware fallback unchanged
- search only a restricted richer temporal/trace feature family already emitted by the current diagnostics
- require seen-scale-only thresholds and do not reselection on N224 target seeds

## Candidate universe
- active family centroid-shell indices from `interface_temporal_diagnostics`
- active family outer/inner ratios from `interface_temporal_diagnostics`
- active spatial coherence / deformation-drive / event-flux summaries from `interface_network_diagnostics`
- active family shell means / cluster means from `interface_spectrum_diagnostics` and `interface_topology_diagnostics`
- no class-count, sample-count, or target-specific feature engineering

## Strongest seen-scale-supported feature families
- `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.swirl_circulation_family.mean_centroid_shell_index`
  - direction: `high`
  - threshold: `1.448579`
  - seen positive range: `[1.448579, 2.071997]`
  - seen baseline range: `[0.000000, 0.000000]`
  - N224 target positive range: `[1.483508, 2.003647]`
  - seen separation gap: `1.448579`
- `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index`
  - direction: `high`
  - threshold: `1.350887`
  - seen positive range: `[1.350887, 1.996959]`
  - seen baseline range: `[0.000000, 0.000000]`
  - N224 target positive range: `[1.353499, 1.861488]`
  - seen separation gap: `1.350887`
- `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.axial_polar_family.mean_centroid_shell_index`
  - direction: `high`
  - threshold: `1.108151`
  - seen positive range: `[1.108151, 1.983580]`
  - seen baseline range: `[0.000000, 0.000000]`
  - N224 target positive range: `[1.109433, 1.769009]`
  - seen separation gap: `1.108151`
- `interface_network_diagnostics.tracks.discrete_channel_track.active_summary.mean_global_channels.deformation_drive`
  - direction: `high`
  - threshold: `0.462423`
  - seen positive range: `[0.462423, 0.642924]`
  - seen baseline range: `[0.000000, 0.000000]`
  - N224 target positive range: `[0.496520, 0.649566]`
  - seen separation gap: `0.462423`
- `interface_network_diagnostics.tracks.discrete_channel_track.active_summary.mean_spatial_coherence`
  - direction: `high`
  - threshold: `0.447672`
  - seen positive range: `[0.447672, 0.730541]`
  - seen baseline range: `[0.000000, 0.000000]`
  - N224 target positive range: `[0.464680, 0.738226]`
  - seen separation gap: `0.447672`
- `interface_spectrum_diagnostics.tracks.discrete_channel_track.active_family_cluster_means.structural_tonic_family`
  - direction: `high`
  - threshold: `0.361719`
  - seen positive range: `[0.361719, 0.495537]`
  - seen baseline range: `[0.000000, 0.000000]`
  - N224 target positive range: `[0.372921, 0.519080]`
  - seen separation gap: `0.361719`
- `interface_network_diagnostics.tracks.discrete_channel_track.active_summary.mean_global_channels.event_flux`
  - direction: `high`
  - threshold: `0.255301`
  - seen positive range: `[0.255301, 0.405040]`
  - seen baseline range: `[0.000000, 0.000000]`
  - N224 target positive range: `[0.265009, 0.425877]`
  - seen separation gap: `0.255301`
- `interface_spectrum_diagnostics.tracks.discrete_channel_track.active_family_cluster_means.axial_polar_family`
  - direction: `high`
  - threshold: `0.103446`
  - seen positive range: `[0.103446, 0.214872]`
  - seen baseline range: `[0.000000, 0.000000]`
  - N224 target positive range: `[0.105300, 0.280199]`
  - seen separation gap: `0.103446`
- `interface_network_diagnostics.tracks.discrete_channel_track.active_summary.axis_balance.x`
  - direction: `low`
  - threshold: `-0.099849`
  - seen positive range: `[-0.149410, -0.099849]`
  - seen baseline range: `[0.000000, 0.000000]`
  - N224 target positive range: `[-0.262910, -0.107090]`
  - seen separation gap: `0.099849`
- `interface_temporal_diagnostics.tracks.discrete_channel_track.active_peak_times.swirl_circulation_family`
  - direction: `high`
  - threshold: `0.090000`
  - seen positive range: `[0.090000, 0.090000]`
  - seen baseline range: `[0.000000, 0.000000]`
  - N224 target positive range: `[0.090000, 0.110000]`
  - seen separation gap: `0.090000`

## Retained compact probe
- feature: `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index`
- direction: `high`
- threshold: `1.350887`
- guard conditions:
  - stage-1 must first predict `nontranslation`
  - stage-2 must first predict `baseline`
  - bidirectional rotation separator must remain inactive
  - sign geometry must already prefer `translation_x_pos`
- this is not a mirrored sign patch; it is a trace-basis bridge for positive late-balanced cases that already look translational in sign space but fell outside the coarse 5-key gate basis

## Results with the retained compact probe
- seen overall: `1.000`
- seen translation: `1.000`
- N224 overall: `1.000`
- N224 translation: `1.000`

## Trigger pattern
- seen triggers: `0`
- target triggers: `1`
- target trigger: `N224 / seed 9 / translation_x_pos_late_balanced` from `baseline` to `translation_x_pos` using feature value `1.861488`

## Interpretation
- the positive late-balanced farther-scale residual is not forcing a mirrored sign patch
- richer temporal/trace diagnostics already contain a clean seen-scale-only support family for it
- the cleanest retained probe is an active family centroid-shell metric from the discrete channel track
- this supports the reading that the positive residual is a **projection / basis miss**, not a sign-asymmetric collapse

## Governance outcome
- keep the overview-first mainline unchanged
- keep the bidirectional rotation separator unchanged
- keep the negative sign-aware fallback unchanged
- do not yet promote a full mirrored positive fallback to the mainline
- next honest step: stress-test this richer temporal/trace positive probe on N224 standard seed-expansion and beyond-N224 before promotion
