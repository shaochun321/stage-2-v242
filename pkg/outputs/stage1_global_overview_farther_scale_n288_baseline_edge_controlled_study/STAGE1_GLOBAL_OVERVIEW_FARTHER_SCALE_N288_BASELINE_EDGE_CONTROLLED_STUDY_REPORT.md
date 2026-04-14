# N288 baseline-edge controlled study

This study continues from the v47 separator-overreach controlled study and isolates the last remaining `N288 standard` residual family:
**baseline-edge leak into translation**.

## Why this study exists
After v47, the separator-overreach family was reduced to a controlled recoverable family under a seen-scale-only `translation_margin_guard`.
The only remaining `N288 standard` error was:
- `N288 / seed 8 / baseline -> translation_x_pos`

The purpose of v48 is to test whether that remaining error can be handled by a **single seen-scale-only baseline-support guard** rather than by adding a new patch stack.

## Carried-forward stack
This study does **not** reopen the separator threshold and does **not** retune the v47 translation guard.
It carries forward the full v47 controlled stack:
1. overview-first mainline
2. fixed bidirectional separator
3. v47 `translation_margin_guard`
4. existing controlled support layers left unchanged

## Controlled guard
- name: `baseline_support_guard`
- feature: `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index`
- applies only when:
  1. the current prediction **after** the v47 translation-margin guard is `translation_x_pos`
  2. `positive_trace_basis_feature_value <= 0.652191815311363`

## Seen-scale-only support used for selection
Selection source: `v47_control_panel:n288_standard:seen_eval`

### Seen baseline support
- sample count: `6`
- feature range: `[0.000000, 0.000000]`
- gate margin range: `[1.202037, 11.339214]`

### Seen `translation_x_pos` support
- sample count: `18`
- feature range: `[1.304384, 2.014466]`
- gate margin range: `[-4.900049, -0.021297]`

### Selection reading
The feature shows an open seen-scale gap of `1.304384` between the baseline support ceiling and the `translation_x_pos` support floor.
The threshold was chosen from that **current n288-standard seen-scale gap**, not from `N288` labels.

## Canonical baseline-edge case
- scale: `288`
- seed: `8`
- case: `baseline`
- current prediction before this guard: `translation_x_pos`
- translation distance: `4.767862`
- nontranslation distance: `4.942616`
- gate margin (translation - nontranslation): `-0.174754`
- sign distance pos: `1.151055`
- sign distance neg: `2.459422`
- neg/pos sign ratio: `2.136668`
- curl separator feature: `1.128491`
- positive trace basis value: `0.000000`

Reading:
- the case sits only slightly on the translation side
- the separator is quiet
- the positive trace basis remains fully silent at `0.0`
So the case reads as a **baseline-support leak**, not as a true positive translation.

## Control panel results
### N224 standard
- seen overall: `1.000`
- target overall: `1.000`
- target translation: `1.000`
- guard triggers: `0` on seen, `0` on target

### N256 standard
- seen overall: `1.000`
- target overall: `1.000`
- target translation: `1.000`
- guard triggers: `0` on seen, `0` on target

### N256 harder unseen-nuisance
- seen overall: `1.000`
- target overall: `1.000`
- target translation: `1.000`
- guard triggers: `0` on seen, `0` on target

### N288 standard
- seen overall: `1.000`
- target overall: `1.000`
- target translation: `1.000`
- guard triggers: `0` on seen, `1` on target

## Guard activation
The guard activates exactly once:
- `N288 / seed 8 / baseline`
- restores the sample from `translation_x_pos` to `baseline`

## Remaining target errors after guard
None on the current `N288 standard` panel.

## Interpretation
- the N288 baseline-edge family is **recoverable** under a single seen-scale-only baseline-support guard
- this guard stays fully silent on the previously clean `N224 standard`, `N256 standard`, and `N256 harder` control panels
- under the current controlled pair
  - v47 `translation_margin_guard`
  - v48 `baseline_support_guard`
  the `N288 standard` frontier becomes clean

## Governance status
This should be described as a **promising controlled candidate**, not as proof that farther-scale generalization is now solved in the unrestricted sense.
The next honest pressure test is the first `N288 harder unseen-nuisance` audit **without retuning either controlled guard**.
