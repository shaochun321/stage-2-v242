# Stage-1 overview-first mainline on harder unseen nuisance profiles

This audit evaluates the v19 fixed overview + HHD-lite + minimal late-soft timing supplement on a panel with **unseen profile combinations**:
- `early_soft`
- `mid_sharp`
- `late_balanced`

## Fixed keys
- gate keys: ['overview_translation_energy_peak_abs', 'overview_translation_quad_xx_mean', 'overview_event_energy_peak_abs', 'hhd_div_to_curl_peak_abs', 'temporal_agg_rotation_mid_to_late_peak_ratio']
- nontranslation keys: ['hhd_curl_energy_peak_abs']
- sign keys: ['overview_translation_dipole_x_mean', 'hhd_div_x_mean']

## Results
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- N160 overall: `1.000`
- N160 translation: `1.000`

## Interpretation
- This is a harder OOD validation than the original richer-profile panel.
- No target-scale re-selection was used.

## Target-scale errors
- none

## Seen-scale errors
- none
