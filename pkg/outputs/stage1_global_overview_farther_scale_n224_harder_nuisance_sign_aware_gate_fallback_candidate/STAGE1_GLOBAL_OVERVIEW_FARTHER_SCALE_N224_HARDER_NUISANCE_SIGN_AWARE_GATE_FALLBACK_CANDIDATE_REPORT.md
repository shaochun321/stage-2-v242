# Stage-1 farther-scale N224 harder unseen-nuisance sign-aware gate-fallback candidate

This stress test keeps the **v32 sign-aware fallback unchanged** and applies it to the harder unseen-nuisance N224 panel (`early_soft / mid_sharp / late_balanced`).

## Selection discipline
- keep the overview-first mainline unchanged
- keep the farther-scale bidirectional rotation separator unchanged
- keep the v32 sign-aware fallback thresholds unchanged
- no target-scale tuning and no harder-panel reselection

## Fixed fallback conditions
- stage2 class must be `baseline`
- `hhd_curl_energy_peak_abs` must be `<= 2.805122`
- `neg_over_pos_sign_ratio` must be `<= 0.402403`
- `translation_distance - nontranslation_distance` must be `<= 0.384508`
- sign geometry must still prefer `translation_x_neg`

## Results
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- N224 overall: `1.000`
- N224 translation: `1.000`
- seen sign-aware fallback activations: `0`
- target sign-aware fallback activations: `0`

## Triggered target fallback
- none

## Remaining errors
- none on the current N224 harder unseen-nuisance panel

## Interpretation
- This is a stricter test than v32 because the harder unseen-nuisance panel changes the profile family while keeping the fallback fixed.
- If the fallback does not trigger spuriously and does not introduce new errors, that is evidence that it is behaving like a controlled low-energy negative-translation recovery rule rather than a panel-specific patch.
- If it fails or misfires, the next branch should move toward richer temporal / trace-aware gate basis work rather than adding another narrow fallback.

## Mainline impact
- keep the overview-first mainline unchanged
- keep the farther-scale bidirectional rotation separator unchanged
- evaluate whether the sign-aware fallback remains a promotable controlled fallback after this harder-nuisance stress test
