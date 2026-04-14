# Stage-1 farther-scale N192 harder nuisance candidate

This audit evaluates the current farther-scale N192 overview-first branch on a panel with **harder unseen nuisance profiles**:
- `early_soft`
- `mid_sharp`
- `late_balanced`

## Selection discipline
- no key reselection
- no threshold retuning on N192 labels
- the existing mid-balanced rotation veto is carried forward unchanged

## Fixed keys
- gate keys: ['overview_translation_energy_peak_abs', 'overview_translation_quad_xx_mean', 'overview_event_energy_peak_abs', 'hhd_div_to_curl_peak_abs', 'temporal_agg_rotation_mid_to_late_peak_ratio']
- nontranslation keys: ['hhd_curl_energy_peak_abs']
- sign keys: ['overview_translation_dipole_x_mean', 'hhd_div_x_mean']
- mid-balanced veto key: `hhd_curl_energy_peak_abs`
- mid-balanced veto threshold: `2.7927037565600394`

## Results
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- N192 overall: `0.750`
- N192 translation: `1.000`

## Interpretation
- This is the next authoritative test after the standard richer-profile N192 veto candidate.
- Because the harder nuisance panel does not contain `mid_balanced`, the carried-forward veto should not be needed unless the profile set is expanded later.
- This therefore checks whether the farther-scale branch survives a harder OOD panel without leaning on the mid-balanced veto path.

## Target-scale veto activations
- none

## Target-scale errors
- N192 seed 7 `rotation_z_pos_late_balanced`: true `rotation_z_pos`, predicted `translation_x_neg` (stage-1 `translation`)
- N192 seed 7 `rotation_z_pos_mid_sharp`: true `rotation_z_pos`, predicted `translation_x_neg` (stage-1 `translation`)
- N192 seed 8 `rotation_z_pos_early_soft`: true `rotation_z_pos`, predicted `translation_x_neg` (stage-1 `translation`)
- N192 seed 8 `rotation_z_pos_late_balanced`: true `rotation_z_pos`, predicted `translation_x_neg` (stage-1 `translation`)
- N192 seed 8 `rotation_z_pos_mid_sharp`: true `rotation_z_pos`, predicted `translation_x_neg` (stage-1 `translation`)

## Seen-scale errors
- none
