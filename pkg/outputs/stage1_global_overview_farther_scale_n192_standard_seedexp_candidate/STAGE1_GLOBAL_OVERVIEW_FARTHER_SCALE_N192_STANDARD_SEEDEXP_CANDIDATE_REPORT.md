# Stage-1 farther-scale N192 standard seed-expansion candidate

This audit keeps the **v23 generalized curl-veto candidate fixed** and evaluates it on one additional unseen N192 seed under the original standard richer-profile panel.

## Selection discipline
- no threshold reselection
- no target-seed tuning
- seen-scale reference remains `N64 / N96 / N128` with seeds `7,8`
- target evaluation adds `N192 seed 9` on the standard richer-profile panel

## Fixed keys
- gate keys: ['overview_translation_energy_peak_abs', 'overview_translation_quad_xx_mean', 'overview_event_energy_peak_abs', 'hhd_div_to_curl_peak_abs', 'temporal_agg_rotation_mid_to_late_peak_ratio']
- nontranslation keys: ['hhd_curl_energy_peak_abs']
- sign keys: ['overview_translation_dipole_x_mean', 'hhd_div_x_mean']
- generalized veto key: `hhd_curl_energy_peak_abs`
- fixed threshold carried from v23: `2.8051216207639436`

## Results
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- N192 seed expansion overall: `1.000`
- N192 seed expansion translation: `1.000`

## Interpretation
- The fixed generalized curl-veto candidate still behaves correctly on an additional unseen N192 standard-panel seed.
- This is a genuine seed expansion because the threshold was carried forward unchanged from v23.
- It is useful positive evidence, but not enough to claim full farther-scale robustness by itself.

## Target-scale veto activations
- none

## Target-scale errors
- none

## Next caution
- This report only expands the standard richer-profile N192 panel by one additional unseen seed.
- The harder-nuisance N192 seed expansion still remains the more important unresolved robustness task.
