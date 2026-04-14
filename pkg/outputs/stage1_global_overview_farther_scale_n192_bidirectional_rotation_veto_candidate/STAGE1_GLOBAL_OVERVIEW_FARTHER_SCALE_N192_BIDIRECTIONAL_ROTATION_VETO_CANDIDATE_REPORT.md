# Stage-1 farther-scale N192 bidirectional rotation-veto candidate

This candidate keeps the current overview-first mainline and the **v23 fixed curl threshold** unchanged, but removes the one-sided sign restriction from the farther-scale safeguard.

## Selection discipline
- no threshold reselection
- no target-seed tuning
- no new local rescue branch
- promote a **sign-agnostic direct rotation veto**: when the mainline predicts translation and `hhd_curl_energy_peak_abs` exceeds the fixed seen-scale rotation separator, map directly to `rotation_z_pos`

## Fixed key
- bidirectional veto key: `hhd_curl_energy_peak_abs`
- fixed threshold carried from v23: `2.8051216207639436`

## Seen-scale feature ranges supporting the rule
- baseline: min `0.162657`, max `1.754943`, mean `1.031909`
- rotation_z_pos: min `3.855300`, max `6.034967`, mean `4.640364`
- translation_x_neg: min `0.202879`, max `1.754943`, mean `1.121903`
- translation_x_pos: min `0.323064`, max `1.754943`, mean `1.097691`

These seen-scale ranges show a clean gap: baseline and both translation signs stay at or below the translation ceiling, while rotation lives well above the fixed threshold.

## Replay results by panel
### standard_original
- Original standard richer-profile N192 panel on seeds 7,8.
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- target overall: `1.000`
- target translation: `1.000`
- target veto activations: none
- target errors: none

### harder_original
- Original harder unseen-nuisance N192 panel on seeds 7,8.
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- target overall: `1.000`
- target translation: `1.000`
- target veto activations:
  - seed 7 `rotation_z_pos_late_balanced`: `translation_x_neg` -> `rotation_z_pos` with `midbalanced_veto_feature`=6.775355
  - seed 7 `rotation_z_pos_mid_sharp`: `translation_x_neg` -> `rotation_z_pos` with `midbalanced_veto_feature`=7.119936
  - seed 8 `rotation_z_pos_early_soft`: `translation_x_neg` -> `rotation_z_pos` with `midbalanced_veto_feature`=6.991132
  - seed 8 `rotation_z_pos_late_balanced`: `translation_x_neg` -> `rotation_z_pos` with `midbalanced_veto_feature`=6.647990
  - seed 8 `rotation_z_pos_mid_sharp`: `translation_x_neg` -> `rotation_z_pos` with `midbalanced_veto_feature`=6.935953
- target errors: none

### standard_seedexp
- Standard richer-profile N192 seed expansion currently including seed 9.
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- target overall: `1.000`
- target translation: `1.000`
- target veto activations: none
- target errors: none

### harder_seedexp
- Harder unseen-nuisance N192 seed expansion on seeds 7,8,9,10,11,12.
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- target overall: `1.000`
- target translation: `1.000`
- target veto activations:
  - seed 11 `rotation_z_pos_early_soft`: `translation_x_pos` -> `rotation_z_pos` with `generalized_veto_feature`=7.230964
  - seed 11 `rotation_z_pos_mid_sharp`: `translation_x_pos` -> `rotation_z_pos` with `generalized_veto_feature`=7.030798
- target errors: none

## Interpretation
- The original farther-scale safeguard was structurally right but too one-sided: it only vetoed negative-translation leaks.
- The replayed v26 rule closes the remaining gap by treating high-curl translation predictions as rotation regardless of sign.
- On all currently tested N192 panels, this yields `1.000 / 1.000` while keeping the threshold fixed and preserving seen-scale cleanliness.

## Next task
- Keep the overview-first mainline and the v26 bidirectional veto fixed.
- Next authoritative task: broaden **standard N192 seed expansion** beyond the current partial extra-seed check, then move to a farther unseen scale beyond N192.
