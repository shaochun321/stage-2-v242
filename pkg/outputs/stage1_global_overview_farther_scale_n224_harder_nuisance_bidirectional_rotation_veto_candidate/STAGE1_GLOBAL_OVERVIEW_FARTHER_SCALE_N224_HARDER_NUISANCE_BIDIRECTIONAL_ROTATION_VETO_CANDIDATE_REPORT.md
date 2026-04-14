# Stage-1 farther-scale N224 harder unseen-nuisance bidirectional rotation-veto candidate

This audit keeps the **v26 sign-agnostic direct rotation veto** fixed and applies it to the first harder unseen-nuisance panel beyond N192.

## Selection discipline
- no threshold reselection
- no target-scale tuning
- no new local rescue branch
- seen-scale reference remains `N64 / N96 / N128` with seeds `7,8`
- target evaluation uses `N224` with seeds `7,8` on the harder unseen-nuisance panel (`early_soft / mid_sharp / late_balanced`)

## Fixed keys
- gate keys: ['overview_translation_energy_peak_abs', 'overview_translation_quad_xx_mean', 'overview_event_energy_peak_abs', 'hhd_div_to_curl_peak_abs', 'temporal_agg_rotation_mid_to_late_peak_ratio']
- nontranslation keys: ['hhd_curl_energy_peak_abs']
- sign keys: ['overview_translation_dipole_x_mean', 'hhd_div_x_mean']
- bidirectional veto key: `hhd_curl_energy_peak_abs`
- fixed threshold carried from v26: `2.8051216207639436`

## Results
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- N224 overall: `1.000`
- N224 translation: `1.000`

## Target-scale veto activations
- none

## Target-scale errors
- none

## Interpretation
- This is the first harder unseen-nuisance probe beyond N192 under a fixed farther-scale rule.
- A clean result here is stronger evidence than the standard panel alone because it tests both farther scale and profile shift at once.
- If this remains clean, the route does not change; the next honest move becomes seed expansion or a still farther scale.
