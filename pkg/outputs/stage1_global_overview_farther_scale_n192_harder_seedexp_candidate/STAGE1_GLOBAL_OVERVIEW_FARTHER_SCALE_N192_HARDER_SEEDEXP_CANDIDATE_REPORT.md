# Stage-1 farther-scale N192 harder seed-expansion candidate

This audit keeps the **v23 generalized curl-veto candidate fixed** and evaluates it across a wider harder-nuisance N192 seed set.

## Selection discipline
- no threshold reselection
- no target-seed tuning
- seen-scale reference remains `N64 / N96 / N128` with seeds `7,8`
- target evaluation expands harder N192 seeds to `7,8,9,10,11,12`

## Fixed keys
- gate keys: ['overview_translation_energy_peak_abs', 'overview_translation_quad_xx_mean', 'overview_event_energy_peak_abs', 'hhd_div_to_curl_peak_abs', 'temporal_agg_rotation_mid_to_late_peak_ratio']
- nontranslation keys: ['hhd_curl_energy_peak_abs']
- sign keys: ['overview_translation_dipole_x_mean', 'hhd_div_x_mean']
- generalized veto key: `hhd_curl_energy_peak_abs`
- fixed threshold carried from v23: `2.8051216207639436`

## Results
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- N192 harder seed expansion overall: `0.967`
- N192 harder seed expansion translation: `1.000`

## Interpretation
- The fixed generalized curl-veto candidate still holds translation separation perfectly across the harder N192 seed expansion.
- The remaining residual is narrower: two seed-11 rotation cases leak into `translation_x_pos`, not `translation_x_neg`.
- This means the v23 mechanism solved the original negative-translation leak family, but not yet the full rotation-vs-translation boundary in both sign directions.

## Target-scale veto activations
- N192 seed 11 `rotation_z_pos_late_balanced` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=7.150639
- N192 seed 7 `rotation_z_pos_late_balanced` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=6.775355
- N192 seed 7 `rotation_z_pos_mid_sharp` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=7.119936
- N192 seed 8 `rotation_z_pos_early_soft` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=6.991132
- N192 seed 8 `rotation_z_pos_late_balanced` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=6.647990
- N192 seed 8 `rotation_z_pos_mid_sharp` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=6.935953

## Target-scale errors
- N192 seed 11 `rotation_z_pos_early_soft`: true `rotation_z_pos`, predicted `translation_x_pos`
- N192 seed 11 `rotation_z_pos_mid_sharp`: true `rotation_z_pos`, predicted `translation_x_pos`

## Next task
- Do **not** reopen the physical core.
- Keep the overview-first mainline unchanged.
- Next authoritative task: derive a **seen-scale-only bidirectional rotation safeguard** (or sign-agnostic rotation veto) that covers both `translation_x_neg` and `translation_x_pos` leakage at N192 harder seed expansion.
