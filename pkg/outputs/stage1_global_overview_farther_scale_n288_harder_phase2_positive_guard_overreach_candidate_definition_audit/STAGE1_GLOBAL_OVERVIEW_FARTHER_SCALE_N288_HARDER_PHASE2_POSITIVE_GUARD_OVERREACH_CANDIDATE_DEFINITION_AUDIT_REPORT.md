# N288 harder phase-2 positive guard overreach candidate-definition audit

This audit does **not** claim a repaired panel.
It defines a single seen-scale-only restore candidate for the repeated `ATLAS-R7` family and checks that the candidate is structurally narrow before any new raw-panel validation is attempted.

## Why this audit exists
`v55` split the phase-2 residuals into two families:
- `ATLAS-R7`: repeated `rotation_z_pos_mid_sharp -> translation_x_pos`
- `ATLAS-R8`: isolated `translation_x_neg_early_soft -> baseline`

The correct next move is to study `R7` first, because it repeats and is clearly a carried-forward positive-guard boundary.

## Candidate
- name: `positive_guard_overreach_restore`
- applies only when:
  1. the positive translation-margin guard would trigger
  2. `hhd_curl_energy_peak_abs > 3.800000`

## Seen-scale-only support used for selection
### Seen `translation_x_pos_mid_sharp` support
- sample count: `6`
- gate margin range: `[-6.413848, -3.185471]`
- curl range: `[0.353817, 1.754943]`

### Seen `rotation_z_pos_mid_sharp` support
- sample count: `6`
- curl range: `[3.863997, 6.034967]`

### Selection reading
The restore floor `3.800000` sits inside the seen-scale-only open gap between:
- max seen positive-translation mid-sharp curl = `1.754943`
- min seen rotation mid-sharp curl = `3.863997`

So the candidate is aimed specifically at **rotation-like high curl that lies outside seen positive-translation support**.

## Static replay on earlier broader target panel (`seeds 7-16`)
Positive translation-margin guard activations on the carried-forward broader panel:
- seed 10 `translation_x_pos_mid_sharp`: label `translation_x_pos`, gate margin `-7.792034`, curl `3.049079`
- seed 7 `translation_x_pos_mid_sharp`: label `translation_x_pos`, gate margin `-7.602716`, curl `3.069346`

Candidate restore activations on that broader panel: `0`
- none

## Static replay on the repeated phase-2 family (`R7`)
- seed 19 `rotation_z_pos_mid_sharp`: label `rotation_z_pos`, gate margin `-3.111529`, curl `7.006549`
- seed 23 `rotation_z_pos_mid_sharp`: label `rotation_z_pos`, gate margin `-3.629646`, curl `7.097276`

Candidate restore activations on `R7`: `2`
- seed 19 `rotation_z_pos_mid_sharp` would activate the restore candidate
- seed 23 `rotation_z_pos_mid_sharp` would activate the restore candidate


## What this audit does and does not prove
### It does support
- `R7` has a narrow seen-scale-only restore candidate
- that candidate is silent on the earlier broader-panel positive true-translation guard activations
- the repeated phase-2 family lies fully above the proposed restore floor

### It does not support
- that the phase-2 panel is already repaired
- that `R7` is now a recoverable controlled family
- that `R8` is answered

## Authoritative next task
Run **N288 harder phase-2 positive guard overreach raw validation**.
Do not retune separator or any carried-forward threshold globally before that validation.
