# Stage-1 farther-scale N224 `translation_x_pos_late_balanced` white-box residual audit

This audit does **not** change the overview-first mainline, the bidirectional rotation separator, or the negative sign-aware fallback. It isolates the remaining `N224 / seed 9 / translation_x_pos_late_balanced -> baseline` error and asks whether it behaves like a simple mirrored version of the rescued negative spill.

## Selection discipline
- keep the overview-first mainline unchanged
- keep the farther-scale bidirectional rotation separator unchanged
- keep the negative sign-aware fallback unchanged
- do not add a mirrored positive fallback during the audit

## Residual anchor case
- case: `translation_x_pos_late_balanced` at `N224 / seed 9`
- stage1 gate margin: `0.679445`
- stage1 prediction: `nontranslation`
- stage2 baseline distance: `0.162249`
- stage2 rotation distance: `6.247609`
- pos/neg sign-distance ratio: `0.239155`
- curl: `0.338687`
- reading: the residual still prefers `translation_x_pos` in sign space and is not a rotation-leak event; it fails before the sign branch is reached.

## Same-seed positive controls at N224
- `translation_x_pos_early_soft`
  - stage1 gate margin: `-3.805640`
  - pos/neg sign-distance ratio: `0.167466`
  - prediction: `translation_x_pos`
- `translation_x_pos_mid_sharp`
  - stage1 gate margin: `-4.529143`
  - pos/neg sign-distance ratio: `0.043050`
  - prediction: `translation_x_pos`
- `translation_x_neg_late_balanced`
  - stage1 gate margin: `-0.495495`
  - pos/neg sign-distance ratio: `11.505035`
  - prediction: `translation_x_neg`

## N224 target seed sweep for `translation_x_pos_late_balanced`
- 5 / 6 target seeds remain clean translation cases
- only `seed 9` flips to `baseline`
- therefore the residual is isolated rather than a generic positive late-balanced collapse

## Seen-support comparison for `translation_x_pos_late_balanced`
- `overview_translation_energy_peak_abs`
  - seen range: `[0.287263, 0.731825]`
  - seen mean: `0.447015`
  - N224 residual value: `0.307074` (inside_seen_support)
  - support margin: `0.000000`
- `overview_translation_quad_xx_mean`
  - seen range: `[0.520625, 0.849836]`
  - seen mean: `0.709336`
  - N224 residual value: `0.373488` (below_seen_min)
  - support margin: `-0.147137`
- `overview_event_energy_peak_abs`
  - seen range: `[0.553564, 1.675083]`
  - seen mean: `1.092174`
  - N224 residual value: `0.598554` (inside_seen_support)
  - support margin: `0.000000`
- `hhd_div_to_curl_peak_abs`
  - seen range: `[4.148029, 25.799333]`
  - seen mean: `11.807334`
  - N224 residual value: `23.427148` (inside_seen_support)
  - support margin: `0.000000`
- `temporal_agg_rotation_mid_to_late_peak_ratio`
  - seen range: `[0.206817, 1.202018]`
  - seen mean: `0.598164`
  - N224 residual value: `2.199967` (above_seen_max)
  - support margin: `0.997949`

## Gate-margin support
- seen gate-margin range: `[-4.297000, -0.269450]`
- residual gate margin: `0.679445`
- residual gate margin outside seen support: `True`
- residual gate-margin support margin: `0.948895`

## Dominant drift axes
- `hhd_div_to_curl_peak_abs`: delta-from-seen-mean `11.619814`, z-score `0.323548`, status `inside_seen_support`
- `temporal_agg_rotation_mid_to_late_peak_ratio`: delta-from-seen-mean `1.601803`, z-score `0.086611`, status `above_seen_max`
- `overview_event_energy_peak_abs`: delta-from-seen-mean `-0.493620`, z-score `-1.236072`, status `inside_seen_support`
- `overview_translation_quad_xx_mean`: delta-from-seen-mean `-0.335848`, z-score `-0.647195`, status `below_seen_min`
- `overview_translation_energy_peak_abs`: delta-from-seen-mean `-0.139941`, z-score `-0.873989`, status `inside_seen_support`

## White-box interpretation
- the residual is **not** a sign collapse: it still prefers `translation_x_pos` in sign space
- it is **not** a rotation leak: curl stays low and the bidirectional separator would not fire
- compared with same-seed `translation_x_pos_early_soft` and `translation_x_pos_mid_sharp`, the failure is profile-specific to `late_balanced`
- the strongest deviations are a timing-ratio inflation and a loss of positive late-balanced quadrupole / energy support
- therefore the current evidence points to a **positive late-balanced gate-basis miss**, not a clean mirrored-positive fallback opportunity

## Governance outcome
- keep the overview-first mainline unchanged
- keep the bidirectional rotation separator unchanged
- keep the negative sign-aware fallback unchanged
- do **not** invent a mirrored positive fallback from this one residual
- next honest branch: richer temporal / trace gate-basis study for positive late-balanced farther-scale residuals
