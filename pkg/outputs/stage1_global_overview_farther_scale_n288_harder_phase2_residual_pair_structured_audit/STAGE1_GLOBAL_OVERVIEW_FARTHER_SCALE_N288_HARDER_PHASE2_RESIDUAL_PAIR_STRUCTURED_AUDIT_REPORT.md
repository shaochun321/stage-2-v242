# N288 harder phase-2 residual pair structured audit

This audit does not add a new rule. It localizes the remaining residuals that appear when the fixed v53 stack is tested on N288 harder target seeds `17-24`.

## Source panel result
- N288 overall: `0.963`
- N288 translation: `0.979`
- remaining target errors: `3`

## Residual family split
- **ATLAS-R7 — positive guard overreach into true rotation**
  - count: `2`
  - cases:
    - seed 19 `rotation_z_pos_mid_sharp`: `rotation_z_pos` -> `translation_x_pos`; gate margin `-3.111529`, curl `7.006549`
    - seed 23 `rotation_z_pos_mid_sharp`: `rotation_z_pos` -> `translation_x_pos`; gate margin `-3.629646`, curl `7.097276`
  - reading: the positive translation-margin guard suppresses the separator on a farther-scale mid-sharp rotation subset with very high curl
  - governance: treat this as the first repeated family and study it before adding any other rule

- **ATLAS-R8 — negative early-soft spill to baseline**
  - count: `1`
  - cases:
    - seed 21 `translation_x_neg_early_soft`: `translation_x_neg` -> `baseline`; gate margin `4.224691`, neg/pos ratio `0.110103`
  - reading: this is not a separator event; the sample spills to baseline before any sign-aware recovery can act
  - governance: do not answer it with a mirrored quick patch yet

## Recommended next task
- run **N288 harder phase-2 positive guard overreach controlled study**
- do **not** retune separator or other carried-forward thresholds first
- keep the isolated negative early-soft spill in the atlas until it repeats or survives a dedicated gate/basis audit
