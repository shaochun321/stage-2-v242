# Stage-1 farther-scale N288 harder target-seed expansion fixed three-guard candidate

This audit carries forward the **fixed three-guard stack** into the harder N288 target panel with target seeds expanded from `7-8` to `7-12`.

## Fixed stack
- overview-first mainline unchanged
- bidirectional rotation separator: `hhd_curl_energy_peak_abs > 2.805122`
- v47 negative translation-margin guard: `gate_margin_translation_minus_nontranslation <= -2.500000` when pre-veto is `translation_x_neg`
- v48 baseline-support guard: `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index <= 0.652192` when current prediction is `translation_x_pos`
- v50 positive translation-margin guard: `gate_margin_translation_minus_nontranslation <= -3.000000` when pre-veto is `translation_x_pos`
- legacy positive bridge retained on `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index` (high / `1.350887`)

## Results
- seen overall: `1.000`
- seen translation: `1.000`
- N288 overall: `0.933`
- N288 translation: `1.000`

## Trigger counts
- seen negative translation-margin guard triggers: `0 `
- target negative translation-margin guard triggers: `7 `
- seen negative fallback triggers: `0 `
- target negative fallback triggers: `0 `
- seen positive bridge triggers: `0 `
- target positive bridge triggers: `0 `
- seen baseline-support guard triggers: `0 `
- target baseline-support guard triggers: `0 `
- seen positive translation-margin guard triggers: `0 `
- target positive translation-margin guard triggers: `2 `

## Remaining target errors
- seed 10 `rotation_z_pos_early_soft`: `rotation_z_pos` -> `translation_x_neg`
- seed 10 `rotation_z_pos_mid_sharp`: `rotation_z_pos` -> `translation_x_neg`
- seed 12 `rotation_z_pos_early_soft`: `rotation_z_pos` -> `translation_x_neg`
- seed 12 `rotation_z_pos_mid_sharp`: `rotation_z_pos` -> `translation_x_neg`

## Interpretation
- this is not a same-panel recheck; it is the first harder N288 target-seed broadening under the fixed three-guard stack
- the only honest question is whether new farther-scale seed families appear without retuning any guard
- if new residuals remain, they should be treated as structured audit targets, not as excuses to silently accumulate rules
