# N288 harder phase-2 negative early-soft spill candidate-definition audit

This audit does **not** claim a verified repaired panel.
It defines a single seen-scale-only candidate for the remaining `ATLAS-R8` family and tests that candidate only by static replay on frozen analysis rows from the carried-forward panels.

## Why this audit exists
After `v57`, the only remaining phase-2 error is `N288 / seed 21 / translation_x_neg_early_soft -> baseline`.
Unlike `R7`, this is a quiet low-curl spill into baseline, so the honest next move is a focused gate/basis study rather than another separator retune.

## Candidate
- name: `negative_trace_basis_bridge`
- applies only when:
  1. the fixed v57 stack still predicts `baseline`
  2. the pre-sign-aware prediction is also `baseline`
  3. `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index >= 1.350000`
  4. `hhd_curl_energy_peak_abs <= 2.805122`
  5. `neg_over_pos_sign_ratio <= 0.402403` with `sign_distance_neg < sign_distance_pos`

## Seen-scale-only support used for selection
### Seen `baseline` trace support
- sample count: `6`
- trace range: `[0.000000, 0.000000]`
- neg/pos ratio range: `[0.696201, 4.550736]`

### Seen `translation_x_neg` trace support
- sample count: `18`
- trace range: `[1.363242, 1.933886]`
- neg/pos ratio range: `[0.001824, 0.223414]`

### Seen `translation_x_neg_early_soft` support
- sample count: `6`
- trace range: `[1.408120, 1.933886]`

### Selection reading
The trace floor `1.350000` sits inside the seen-scale-only open gap between:
- max seen baseline trace = `0.000000`
- min seen negative-translation trace = `1.363242`

So the candidate keeps the carried-forward negative sign-coherence rule but adds a trace-supported requirement aimed specifically at baseline spills that still sit inside the observed negative-translation trace band.

## Static replay on earlier broader target panel (`seeds 7-16`)
- overall: `1.000`
- translation: `1.000`
- candidate activations: `0`
- none

## Static replay on current phase-2 source panel (`v57` frozen rows)
- seen overall: `1.000`
- seen translation: `1.000`
- phase-2 overall: `1.000`
- phase-2 translation: `1.000`
- candidate activations: `1`
- seed 21 `translation_x_neg_early_soft`: label `translation_x_neg`, gate margin `4.224691`, neg/pos ratio `0.110103`, curl `0.944454`, trace `1.354960`

## What this audit does and does not prove
### It does support
- `R8` now has a narrow seen-scale-only candidate rather than only an atlas entry
- the candidate is silent on seen rows and on the earlier broader N288 harder target panel
- on frozen `v57` phase-2 rows, the candidate activates only on the canonical `R8` case and clears the panel

### It does not support
- that `R8` is already a verified recoverable controlled family
- that the phase-2 panel has already been repaired by raw-panel rerun
- that farther-scale closure should be claimed now

## Authoritative next task
Run **N288 harder phase-2 negative early-soft spill raw validation** on the fixed `v57` stack plus this candidate only.
Do **not** retune separator, fallback, bridge, or any carried-forward threshold globally before that validation.
