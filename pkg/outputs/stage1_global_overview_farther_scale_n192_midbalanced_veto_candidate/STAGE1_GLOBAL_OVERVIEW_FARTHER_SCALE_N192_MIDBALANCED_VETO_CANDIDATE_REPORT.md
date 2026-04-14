# Stage-1 farther-scale N192 mid-balanced veto candidate

This candidate keeps the v20 overview-first mainline intact and adds one seen-scale-only mid-balanced rotation veto to handle the residual N192 `rotation_z_pos_mid_balanced` leakage.

## Selection discipline
- the base overview-first mainline is unchanged
- the veto key/threshold were chosen using **seen-scale-only** mid-balanced translation-vs-rotation separation
- N192 labels were **not** used to select the veto rule

## Fixed keys
- gate keys: ['overview_translation_energy_peak_abs', 'overview_translation_quad_xx_mean', 'overview_event_energy_peak_abs', 'hhd_div_to_curl_peak_abs', 'temporal_agg_rotation_mid_to_late_peak_ratio']
- nontranslation keys: ['hhd_curl_energy_peak_abs']
- sign keys: ['overview_translation_dipole_x_mean', 'hhd_div_x_mean']
- mid-balanced veto key: `hhd_curl_energy_peak_abs`
- mid-balanced veto threshold: `2.7927037565600394`

## Results
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- N192 overall: `1.000`
- N192 translation: `1.000`

## Interpretation
- The residual farther-scale leak is specifically a mid-balanced rotation-to-translation confusion.
- A single seen-scale-derived veto is sufficient to remove that leak while preserving clean seen-scale behavior.
- This remains lower-complexity than reopening local rescue logic, but should still be treated as a farther-scale candidate until verified on harder N192 nuisance.

## Veto activations on target scale
- N192 seed 7 `rotation_z_pos_mid_balanced` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=6.811319
- N192 seed 8 `rotation_z_pos_mid_balanced` vetoed from `translation_x_neg` to `rotation_z_pos` using `hhd_curl_energy_peak_abs`=7.085793

## Remaining target errors
- none
