# Stage-1 farther-scale N288 harder broader target-seed expansion under the fixed v52 stack

This protocol carries forward the full v52 stack unchanged and tests it on a broader N288 harder target-seed panel (`seeds 7-16`). No thresholds were re-selected and no new rule was added.

## Fixed carried-forward stack
- separator: `hhd_curl_energy_peak_abs > 2.805122`
- negative fallback: `neg_over_pos <= 0.402403` and `gate_margin <= 0.384508` when nontranslation baseline-like
- negative translation-margin guard: `gate_margin_translation_minus_nontranslation <= -2.500000` when pre-veto is `translation_x_neg`
- positive trace-basis bridge: `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index >= 1.350887`
- baseline-support guard: `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index <= 0.652192` when current prediction is `translation_x_pos`
- positive translation-margin guard: `gate_margin_translation_minus_nontranslation <= -3.000000` when pre-veto is `translation_x_pos`
- negative guard overreach restore: restore separator when the negative translation-margin guard would trigger but `hhd_curl_energy_peak_abs > 3.200000`

## Results
- seen overall: `1.000`
- seen translation: `1.000`
- N288 overall: `0.963`
- N288 translation: `0.979`

## Trigger counts (target)
- negative translation-margin guard: `1 `
- negative guard overreach restore: `1 `
- negative fallback: `0 `
- positive trace bridge: `0 `
- baseline-support guard: `0 `
- positive translation-margin guard: `2 `

## Remaining target errors
- seed 19 `rotation_z_pos_mid_sharp`: `rotation_z_pos` -> `translation_x_pos`
- seed 21 `translation_x_neg_early_soft`: `translation_x_neg` -> `baseline`
- seed 23 `rotation_z_pos_mid_sharp`: `rotation_z_pos` -> `translation_x_pos`

## Interpretation
- if this phase-2 panel stays clean, the fixed v53 stack has survived another harder N288 target-seed expansion without additional tuning
- if new residuals appear, the right conclusion is not mainline collapse but another carried-forward stack boundary, and any response must return to atlas-first residual discipline
