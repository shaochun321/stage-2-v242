# Stage-1 farther-scale N288 harder phase-2 positive guard overreach raw validation

This protocol performs a raw-panel validation of the phase-2 positive-guard overreach restore candidate defined in v56. The fixed carried-forward stack is unchanged except for adding the candidate exactly as defined there.

## Fixed carried-forward stack + candidate
- separator: `hhd_curl_energy_peak_abs > 2.805122`
- negative fallback: `neg_over_pos <= 0.402403` and `gate_margin <= 0.384508` when nontranslation baseline-like
- negative translation-margin guard: `gate_margin_translation_minus_nontranslation <= -2.500000` when pre-veto is `translation_x_neg`
- positive trace-basis bridge: `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index >= 1.350887`
- baseline-support guard: `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index <= 0.652192` when current prediction is `translation_x_pos`
- positive translation-margin guard: `gate_margin_translation_minus_nontranslation <= -3.000000` when pre-veto is `translation_x_pos`
- negative guard overreach restore: restore separator when the negative translation-margin guard would trigger but `hhd_curl_energy_peak_abs > 3.200000`
- positive guard overreach restore: restore separator when the positive translation-margin guard would trigger but `hhd_curl_energy_peak_abs > 3.800000`

## Results
- seen overall: `1.000`
- seen translation: `1.000`
- N288 overall: `0.988`
- N288 translation: `0.979`

## Trigger counts (target)
- negative translation-margin guard: `1 `
- negative guard overreach restore: `1 `
- negative fallback: `0 `
- positive trace bridge: `0 `
- baseline-support guard: `0 `
- positive translation-margin guard: `2 `
- positive guard overreach restore: `2 `

## Remaining target errors
- seed 21 `translation_x_neg_early_soft`: `translation_x_neg` -> `baseline`

## Interpretation
- this result is only about ATLAS-R7 raw validation on the phase-2 target-seed panel
- ATLAS-R8 remains unresolved and should not be silently folded into the same study
