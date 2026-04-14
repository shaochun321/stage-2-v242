# Stage-1 fixed overview + HHD-lite hybrid candidate

This candidate combines the strongest fixed overview channels with a small HHD-lite augmentation.

## Selection discipline
- candidate chosen by constrained **seen-scale-only** search
- target-scale labels were **not** used to select the feature set

## Fixed keys
- gate keys: ['overview_translation_energy_peak_abs', 'overview_translation_quad_xx_mean', 'overview_event_energy_peak_abs', 'hhd_div_to_curl_peak_abs']
- nontranslation keys: ['hhd_curl_energy_peak_abs']
- sign keys: ['overview_translation_dipole_x_mean', 'hhd_div_x_mean']

## Results
- seen-scale overall: `0.983`
- seen-scale translation: `0.972`
- N160 overall: `0.950`
- N160 translation: `0.917`

## Interpretation
- This is the first non-probe-informed hybrid candidate that meaningfully combines overview-first and decomposition-style channels.
- It preserves strong seen-scale compatibility while improving N160 richer-profile generalization.
- The remaining failure is a single late-soft positive translation case routed into the nontranslation branch.
- This makes the hybrid line a stronger next-step candidate than either the pure temporal overview or the HHD-lite-only proxy.

## Remaining errors
- N160 seed 8 `translation_x_pos_late_soft`: true `translation_x_pos`, predicted `baseline` (stage-1 `nontranslation`)

## Seen-scale errors
- N64 seed 8 `translation_x_pos_late_soft`: true `translation_x_pos`, predicted `baseline` (stage-1 `nontranslation`)
