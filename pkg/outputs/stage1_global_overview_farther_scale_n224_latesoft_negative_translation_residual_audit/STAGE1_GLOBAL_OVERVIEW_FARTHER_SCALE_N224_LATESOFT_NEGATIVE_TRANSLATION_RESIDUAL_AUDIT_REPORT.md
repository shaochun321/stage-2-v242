# Stage-1 farther-scale N224 late-soft negative-translation residual audit

This audit examines the **single remaining v29 residual** without changing the mainline architecture or the farther-scale separator rule.

## Audit discipline
- keep the overview-first mainline fixed
- keep the v26/v28 sign-agnostic direct rotation separator fixed
- no threshold reselection
- no target-scale tuning
- use a minimal raw comparison panel only to explain the residual geometry

## Residual under audit
- scale: `N224`
- seed: `9`
- case: `translation_x_neg_late_soft`
- observed v29 prediction: `baseline`

## Gate geometry
- N224 residual translation distance: `3.814702`
- N224 residual nontranslation distance: `3.716448`
- gate margin (`translation - nontranslation`): `0.098254`
- interpretation: the sample falls only slightly onto the nontranslation side of the stage-1 gate

## Why this is **not** a sign failure
- sign distance to `translation_x_pos`: `4.072318`
- sign distance to `translation_x_neg`: `0.390142`
- if the sample had stayed inside the translation branch, it would still decode as `translation_x_neg`

## Why this is **not** a rotation-separator mistake
- curl feature (`hhd_curl_energy_peak_abs`): `0.338687`
- stage-2 baseline distance: `0.161553`
- stage-2 rotation distance: `6.200972`
- the farther-scale separator does not trigger here because this is not a high-curl rotation leak shape

## Dominant gate-feature drifts pushing the sample away from translation
- `overview_translation_energy_peak_abs`: delta `-2.747941` (toward translation), raw `0.251964`
- `overview_event_energy_peak_abs`: delta `2.682286` (toward nontranslation), raw `0.516483`
- `overview_translation_quad_xx_mean`: delta `0.143314` (toward nontranslation), raw `0.387782`
- `hhd_div_to_curl_peak_abs`: delta `0.139126` (toward nontranslation), raw `23.427148`
- `temporal_agg_rotation_mid_to_late_peak_ratio`: delta `-0.118531` (toward translation), raw `1.812979`

## Direct N192 -> N224 comparison for the same seed/case (`translation_x_neg_late_soft`, seed 9)
- `overview_translation_energy_peak_abs`: N192 `0.572978` -> N224 `0.251964` (delta `-0.321014`)
- `overview_translation_quad_xx_mean`: N192 `0.904995` -> N224 `0.387782` (delta `-0.517212`)
- `overview_event_energy_peak_abs`: N192 `0.939133` -> N224 `0.516483` (delta `-0.422650`)
- `hhd_div_to_curl_peak_abs`: N192 `11.474291` -> N224 `23.427148` (delta `11.952857`)
- `temporal_agg_rotation_mid_to_late_peak_ratio`: N192 `0.580260` -> N224 `1.812979` (delta `1.232720`)
- `hhd_curl_energy_peak_abs`: N192 `1.133213` -> N224 `0.338687` (delta `-0.794526`)
- `overview_translation_dipole_x_mean`: N192 `0.384578` -> N224 `0.200455` (delta `-0.184123`)
- `hhd_div_x_mean`: N192 `0.160922` -> N224 `0.076376` (delta `-0.084546`)

## Reading of the drift
- translation energy drops substantially
- translation quadrupole strength drops substantially
- event-energy overview also drops
- the mid-to-late timing ratio rises sharply
- the sample therefore looks less like a compact late-soft translation response and more like a weak nontranslation / baseline-adjacent event at the stage-1 gate

## Bottom line
**This residual is a narrow farther-scale late-soft gate-boundary drift for negative translation.**
It is not evidence of a generic farther-scale collapse, not evidence that the sign readout failed, and not evidence that the rotation separator is falsely deleting real translations.

## Immediate next task
Run a seen-scale-only late-soft negative-translation boundary study at `N224` before changing the mainline. The aim is to determine whether a low-complexity, non-target-tuned gate refinement can explain the residual without reopening local rescue or the physical core.
