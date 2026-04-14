# Stage-1 fixed overview + HHD-lite + minimal late-soft timing supplement

This candidate adds one seen-scale-selected temporal timing ratio to the fixed overview + HHD-lite hybrid to repair the residual `translation_x_pos_late_soft` miss.

## Selection discipline
- supplement selected by **seen-scale-only** search
- target-scale labels were **not** used to choose the extra key

## Fixed keys
- base gate keys: ['overview_translation_energy_peak_abs', 'overview_translation_quad_xx_mean', 'overview_event_energy_peak_abs', 'hhd_div_to_curl_peak_abs']
- late-soft supplement: `temporal_agg_rotation_mid_to_late_peak_ratio`
- full gate keys: ['overview_translation_energy_peak_abs', 'overview_translation_quad_xx_mean', 'overview_event_energy_peak_abs', 'hhd_div_to_curl_peak_abs', 'temporal_agg_rotation_mid_to_late_peak_ratio']
- nontranslation keys: ['hhd_curl_energy_peak_abs']
- sign keys: ['overview_translation_dipole_x_mean', 'hhd_div_x_mean']

## Results
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- N192 overall: `0.900`
- N192 translation: `1.000`

## Interpretation
- A single timing ratio is sufficient to repair the residual late-soft miss in both seen scales and N160.
- This keeps the overview-first branch low-complexity and avoids returning to local rescue logic.
- The added key is timing-aware rather than probe-informed.

## Remaining errors
- N192 seed 7 `rotation_z_pos_mid_balanced`: true `rotation_z_pos`, predicted `translation_x_neg` (stage-1 `translation`)
- N192 seed 8 `rotation_z_pos_mid_balanced`: true `rotation_z_pos`, predicted `translation_x_neg` (stage-1 `translation`)

## Seen-scale errors
- none
