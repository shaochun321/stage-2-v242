# Stage-1 farther-scale N224 standard seed-expansion bidirectional rotation-veto candidate

This audit keeps the **v26/v28 sign-agnostic direct rotation veto** fixed and broadens the target seed set for the standard richer-profile N224 panel.

## Selection discipline
- no threshold reselection
- no target-scale tuning
- no new local rescue branch
- seen-scale reference remains `N64 / N96 / N128` with seeds `7,8`
- target evaluation uses `N224` with seeds `7,8,9,10,11,12` on the standard richer-profile panel

## Fixed keys
- gate keys: ['overview_translation_energy_peak_abs', 'overview_translation_quad_xx_mean', 'overview_event_energy_peak_abs', 'hhd_div_to_curl_peak_abs', 'temporal_agg_rotation_mid_to_late_peak_ratio']
- nontranslation keys: ['hhd_curl_energy_peak_abs']
- sign keys: ['overview_translation_dipole_x_mean', 'hhd_div_x_mean']
- bidirectional veto key: `hhd_curl_energy_peak_abs`
- fixed threshold carried from v26/v28: `2.8051216207639436`

## Seen-scale feature ranges supporting the rule
- baseline: min `0.162657`, max `1.754943`, mean `1.031909`
- rotation_z_pos: min `3.770739`, max `5.998928`, mean `4.633508`
- translation_x_neg: min `0.191804`, max `1.754943`, mean `1.117465`
- translation_x_pos: min `0.255941`, max `1.754943`, mean `1.093266`

## Results
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- N224 overall: `0.983`
- N224 translation: `0.972`

## Target-scale veto activations
- N224 seed 10 `rotation_z_pos_mid_balanced` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=7.110485
- N224 seed 7 `rotation_z_pos_mid_balanced` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=5.931056
- N224 seed 9 `rotation_z_pos_mid_balanced` vetoed from `translation_x_pos` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=5.116758

## Target-scale errors
- N224 seed 9 `translation_x_neg_late_soft`: true `translation_x_neg`, predicted `baseline`

## Interpretation
- The fixed farther-scale separator does not generically collapse at N224 under seed expansion.
- The current residual is narrow: one late-soft negative-translation case crosses the stage-1 translation/nontranslation boundary and lands in baseline.
- This is evidence of a structured farther-scale residual, not automatic proof that the overview-first route or the physical core should be abandoned.

## Next task
- Keep the overview-first mainline and the v26/v28 farther-scale safeguard fixed.
- Diagnose the remaining N224 `translation_x_neg_late_soft -> baseline` residual before inventing another farther-scale rule family.
- Only after that, decide whether harder N224 seed expansion or a still farther unseen scale is the better next pressure test.
