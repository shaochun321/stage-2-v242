# Stage-1 farther-scale N224 sign-aware gate-fallback candidate

This study asks a narrow question: can the unique `N224 / seed 9 / translation_x_neg_late_soft -> baseline` residual be cleanly recovered by a **seen-scale-only sign-aware fallback**, without changing the overview-first mainline or the farther-scale bidirectional rotation separator?

## Selection discipline
- keep the v26/v28 farther-scale separator unchanged
- no threshold reselection on target-scale labels
- fallback may only use seen-scale-derived thresholds
- fallback is allowed only after stage1 routes into nontranslation and stage2 would otherwise choose `baseline`

## Fallback conditions
- stage2 class must be `baseline`
- `hhd_curl_energy_peak_abs` must be `<= 2.805122`
- `neg_over_pos_sign_ratio` must be `<= 0.402403`
- `translation_distance - nontranslation_distance` must be `<= 0.384508`
- sign geometry must still prefer `translation_x_neg`

## Seen-scale threshold sources
- max seen `translation_x_neg_late_soft` gate margin: `-0.433021`
- min seen `baseline` gate margin: `1.202037`
- resulting bridge gate-margin threshold: `0.384508`
- max seen `translation_x_neg_late_soft` neg/pos sign ratio: `0.402403`

## Results
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- N224 overall: `1.000`
- N224 translation: `1.000`
- seen sign-aware fallback activations: `0`
- target sign-aware fallback activations: `1`

## Triggered target fallback
- N224 seed 9 `translation_x_neg_late_soft`
  - label: `translation_x_neg`
  - gate margin: `0.098254`
  - neg/pos sign ratio: `0.095803`
  - curl: `0.338687`

## Remaining errors
- none on the current N224 standard seed-expansion panel

## Interpretation
- The v31 boundary study was right that no clean repair existed **inside the current five-key gate family alone**.
- The present result shows that a **sign-aware fallback layer** can still recover the residual cleanly on the current N224 standard seed-expansion panel.
- This works because the residual remains strongly coherent with `translation_x_neg` sign geometry while also staying far below the farther-scale rotation-separator curl regime.
- This should still be treated as a controlled fallback branch, not as proof that all farther-scale late-soft residuals are solved in general.

## Mainline impact
- keep the overview-first mainline unchanged
- keep the farther-scale bidirectional rotation separator unchanged
- treat the sign-aware fallback as a **candidate controlled fallback layer** pending stress-testing on harder nuisance / wider farther-scale audits
- next authoritative task: test this fallback against N224 harder nuisance before any broader promotion
