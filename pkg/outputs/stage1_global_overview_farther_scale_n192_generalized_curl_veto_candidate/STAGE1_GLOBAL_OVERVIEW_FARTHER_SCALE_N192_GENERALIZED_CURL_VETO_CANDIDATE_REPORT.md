# Stage-1 farther-scale N192 generalized curl-veto candidate

This candidate upgrades the earlier profile-specific N192 veto into a **profile-general seen-scale-only curl veto**.

## Why this candidate exists
- The v21 farther-scale branch passed the standard richer-profile N192 panel with a `mid_balanced`-specific rotation veto.
- The v22 harder nuisance audit then failed at N192 with five `rotation_z_pos -> translation_x_neg` leaks across `early_soft / mid_sharp / late_balanced`.
- This suggested that the real reusable mechanism is broader than a single-profile `mid_balanced` exception.

## Selection discipline
- threshold selected from **seen-scale-only** harder-profile separation
- no N192 labels used for threshold selection
- keep the v20/v21 overview-first mainline unchanged
- add one profile-general rotation veto only when the mainline predicts `translation_x_neg`

## Fixed keys
- gate keys: ['overview_translation_energy_peak_abs', 'overview_translation_quad_xx_mean', 'overview_event_energy_peak_abs', 'hhd_div_to_curl_peak_abs', 'temporal_agg_rotation_mid_to_late_peak_ratio']
- nontranslation keys: ['hhd_curl_energy_peak_abs']
- sign keys: ['overview_translation_dipole_x_mean', 'hhd_div_x_mean']
- generalized veto key: `hhd_curl_energy_peak_abs`
- max seen harder `translation_x_neg` value: `1.7549433118626119`
- min seen harder `rotation_z_pos` value: `3.855299929665275`
- selected threshold: `2.8051216207639436`
- seen-scale separation margin: `2.100356617802663`

## Harder nuisance results
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- N192 overall: `1.000`
- N192 translation: `1.000`

## Standard richer-profile replay
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- N192 overall: `1.000`
- N192 translation: `1.000`

## Interpretation
- The N192 harder nuisance failures were not evidence of generic farther-scale collapse.
- They were a specific family of rotation-to-negative-translation leaks with high curl energy.
- A single seen-scale-only generalized curl veto repairs that family without damaging seen-scale behavior or the earlier standard richer-profile farther-scale result.

## Harder target-scale veto activations
- N192 seed 7 `rotation_z_pos_late_balanced` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=6.775355
- N192 seed 7 `rotation_z_pos_mid_sharp` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=7.119936
- N192 seed 8 `rotation_z_pos_early_soft` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=6.991132
- N192 seed 8 `rotation_z_pos_late_balanced` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=6.647990
- N192 seed 8 `rotation_z_pos_mid_sharp` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=6.935953

## Harder target-scale errors
- none

## Next caution
- This is the first farther-scale candidate that now clears both the standard richer-profile panel and the harder N192 nuisance panel with a single seen-scale-only curl veto mechanism.
- It is stronger than the profile-specific `mid_balanced` veto because it points to a broader reusable separation rule.
- It still should not be over-promoted to “farther-scale solved forever.” The next honest task is additional seed expansion and/or another farther unseen scale before making stronger invariance claims.
