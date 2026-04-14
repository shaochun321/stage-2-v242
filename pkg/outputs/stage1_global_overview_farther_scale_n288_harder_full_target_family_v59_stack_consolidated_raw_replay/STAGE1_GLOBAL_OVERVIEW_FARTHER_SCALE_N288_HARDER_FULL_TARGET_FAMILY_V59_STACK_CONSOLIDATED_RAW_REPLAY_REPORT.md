# Stage-1 farther-scale N288 harder full target family v59-stack consolidated raw replay

This protocol rebuilds the full earlier-plus-phase2 N288 harder target family from source and replays the fixed v59 stack with no retuning.

## Fixed v59 stack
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
- target seeds: `7-24` (18 seeds)

## Trigger counts (target)
- negative translation-margin guard: `8 `
- negative guard overreach restore: `5 `
- negative fallback: `0 `
- positive trace bridge: `0 `
- baseline-support guard: `0 `
- positive translation-margin guard: `4 `
- positive guard overreach restore: `2 `
- negative trace-basis bridge: `1 `

## Negative trace-basis bridge activations (target)
- seed 21 `translation_x_neg_early_soft`: label `translation_x_neg`, gate margin `4.224691`, neg/pos ratio `0.110103`, curl `0.944454`, trace `1.354960`

## Remaining target errors
- none

## Interpretation
- this is the first full earlier-plus-phase2 raw replay under the frozen v59 stack
- a clean result means the earlier broader seeds do not reopen the line after the ATLAS-R8 bridge is added
- even a clean replay still supports only controlled recoverability, not unrestricted scale closure or direct symbolic emission from the body
