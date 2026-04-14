# Stage-1 farther-scale N288 harder phase-2 negative early-soft spill raw validation

This protocol performs a raw-panel validation of the phase-2 negative early-soft spill bridge defined in v58. The fixed carried-forward v57 stack is unchanged except for adding the candidate exactly as defined there.

## Fixed carried-forward stack + candidate
- separator: `hhd_curl_energy_peak_abs > 2.805122`
- negative fallback: `neg_over_pos <= 0.402403` and `gate_margin <= 0.384508` when nontranslation baseline-like
- negative translation-margin guard: `gate_margin_translation_minus_nontranslation <= -2.500000` when pre-veto is `translation_x_neg`
- positive trace-basis bridge: `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index >= 1.350887`
- baseline-support guard: `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index <= 0.652192` when current prediction is `translation_x_pos`
- positive translation-margin guard: `gate_margin_translation_minus_nontranslation <= -3.000000` when pre-veto is `translation_x_pos`
- negative guard overreach restore: restore separator when the negative translation-margin guard would trigger but `hhd_curl_energy_peak_abs > 3.200000`
- positive guard overreach restore: restore separator when the positive translation-margin guard would trigger but `hhd_curl_energy_peak_abs > 3.800000`
- negative trace-basis bridge: when the fixed v57 stack still predicts `baseline`, pre-sign-aware prediction is also `baseline`, `hhd_curl_energy_peak_abs <= 2.805122`, `neg_over_pos <= 0.402403` with `sign_distance_neg < sign_distance_pos`, and `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index >= 1.350000`, restore to `translation_x_neg`

## Results
- seen overall: `1.000`
- seen translation: `1.000`
- N288 overall: `1.000`
- N288 translation: `1.000`

## Trigger counts (target)
- negative translation-margin guard: `1 `
- negative guard overreach restore: `1 `
- negative fallback: `0 `
- positive trace bridge: `0 `
- baseline-support guard: `0 `
- positive translation-margin guard: `2 `
- positive guard overreach restore: `2 `
- negative trace-basis bridge: `1 `

## Negative trace-basis bridge activations (target)
- seed 21 `translation_x_neg_early_soft`: label `translation_x_neg`, gate margin `4.224691`, neg/pos ratio `0.110103`, curl `0.944454`, trace `1.354960`

## Remaining target errors
- none

## Interpretation
- this result is about ATLAS-R8 raw validation on the phase-2 target-seed panel
- if seen scales remain clean and the target panel clears, the family upgrades from candidate-defined to recoverable controlled family
- this still does not justify narrating unrestricted all-scale closure or conflating the bridge with proof that compensation is unnecessary
