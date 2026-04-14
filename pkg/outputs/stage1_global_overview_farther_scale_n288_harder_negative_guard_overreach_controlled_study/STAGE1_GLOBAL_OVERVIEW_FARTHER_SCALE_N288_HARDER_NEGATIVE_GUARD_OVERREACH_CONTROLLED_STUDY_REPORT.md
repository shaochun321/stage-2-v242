# Stage-1 farther-scale N288 harder negative guard overreach controlled study

This study isolates the new harder-panel residual family exposed by N288 harder target-seed expansion: the carried-forward v47 negative translation-margin guard suppresses the separator on a small set of true rotation cases and leaves them as `translation_x_neg`.

## Carried-forward stack
- overview-first mainline unchanged
- fixed bidirectional separator: `hhd_curl_energy_peak_abs > 2.805122`
- carried-forward negative translation-margin guard: `gate_margin_translation_minus_nontranslation <= -2.500000` when pre-veto is `translation_x_neg`
- carried-forward baseline-support guard: `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index <= 0.652192` when current prediction is `translation_x_pos`
- carried-forward positive translation-margin guard: `gate_margin_translation_minus_nontranslation <= -3.000000` when pre-veto is `translation_x_pos`

## Controlled anti-overreach candidate
- name: `negative_guard_overreach_restore`
- applies only when the negative translation-margin guard would trigger **and** `hhd_curl_energy_peak_abs > 3.200000`
- action: restore the separator instead of suppressing it
- governance status: controlled candidate only; not a promotable seen-scale-only mainline rule

## Results
- seen overall: `1.000`
- seen translation: `1.000`
- N288 overall: `1.000`
- N288 translation: `1.000`

## Trigger counts
- seen negative translation-margin guard triggers: `0 `
- target negative translation-margin guard triggers: `7 `
- seen negative guard overreach restores: `0 `
- target negative guard overreach restores: `4 `
- seen negative fallback triggers: `0 `
- target negative fallback triggers: `0 `
- seen positive bridge triggers: `0 `
- target positive bridge triggers: `0 `
- seen baseline-support guard triggers: `0 `
- target baseline-support guard triggers: `0 `
- seen positive translation-margin guard triggers: `0 `
- target positive translation-margin guard triggers: `2 `

## Remaining target errors
- none

## Interpretation
- the v47 negative translation-margin guard is now shown to have a sharper applicability boundary than the fixed three-guard stack previously assumed
- the new harder-seed failures are not evidence that the overview-first mainline collapsed; they are evidence that one carried-forward compensator had become too permissive on a new farther-scale rotation family
- because the new ceiling is not seen-scale-only, it must remain a controlled candidate rather than a promotable mainline rule
