# Stage-1 farther-scale N224 bidirectional rotation-veto candidate

This audit keeps the **v26 sign-agnostic direct rotation veto** fixed and applies it to the first farther unseen scale beyond N192 under the original standard richer-profile panel.

## Selection discipline
- no threshold reselection
- no target-scale tuning
- no new local rescue branch
- seen-scale reference remains `N64 / N96 / N128` with seeds `7,8`
- target evaluation uses `N224` with seeds `7,8` on the standard richer-profile panel

## Fixed keys
- gate keys: ['overview_translation_energy_peak_abs', 'overview_translation_quad_xx_mean', 'overview_event_energy_peak_abs', 'hhd_div_to_curl_peak_abs', 'temporal_agg_rotation_mid_to_late_peak_ratio']
- nontranslation keys: ['hhd_curl_energy_peak_abs']
- sign keys: ['overview_translation_dipole_x_mean', 'hhd_div_x_mean']
- bidirectional veto key: `hhd_curl_energy_peak_abs`
- fixed threshold carried from v26: `2.8051216207639436`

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
- This is the first concrete beyond-N192 probe under a fixed farther-scale rule.
- If the audit stays clean, the current route remains overview-first with the v26 farther-scale safeguard carried forward unchanged.
- If the audit fails, that is evidence about the limit of the current farther-scale separator, not automatic proof that the physical core is dead.

## Next task
- Keep the overview-first mainline and the v26 farther-scale safeguard fixed.
- If N224 standard passes cleanly, the next authoritative task is N224 harder unseen-nuisance validation before claiming a broader farther-scale regime.
- If N224 standard fails, diagnose whether the residual is a narrow structured leak or a broader collapse before changing route.
