# N288 positive separator-overreach controlled study

This study continues from the fixed two-guard `N288 harder unseen-nuisance` probe and isolates the new harder-panel residual family:
**positive separator overreach into true translation**.

## Why this study exists
After the v47 and v48 controlled guards, `N288 standard` became clean, but the first `N288 harder unseen-nuisance` panel still left one residual:
- `N288 / seed 7 / translation_x_pos_mid_sharp -> rotation_z_pos`

The purpose of v50 is to test whether that new harder-panel error can be handled by a **single seen-scale-only positive translation-margin guard** rather than by reopening the separator threshold or adding a wider patch stack.

## Carried-forward stack
This study does **not** reopen the separator threshold, the v47 negative translation-margin guard, or the v48 baseline-support guard.
It carries forward the full controlled stack:
1. overview-first mainline
2. fixed bidirectional separator
3. v47 `translation_margin_guard`
4. v48 `baseline_support_guard`
5. existing controlled support layers left unchanged

## Controlled guard
- name: `positive_translation_margin_guard`
- applies only when:
  1. the fixed bidirectional separator would trigger
  2. the pre-veto prediction is already `translation_x_pos`
  3. `gate_margin_translation_minus_nontranslation <= -3.000000`

## Seen-scale-only support used for selection
Selection source: `n288_harder:seen_eval`

### Seen `translation_x_pos_mid_sharp` support
- sample count: `6`
- gate margin range: `[-6.504901, -3.244975]`
- pos/neg sign ratio range: `[0.000745, 0.043210]`
- curl separator feature range: `[0.353817, 1.754943]`

### Selection reading
The threshold was chosen as a relaxed floor above the least-negative seen `translation_x_pos_mid_sharp` gate margin.
It was **not** chosen from `N288` target labels.

## Canonical positive-overreach case
- scale: `288`
- seed: `7`
- case: `translation_x_pos_mid_sharp`
- current pre-veto prediction: `translation_x_pos`
- translation distance: `24.007278`
- nontranslation distance: `31.894795`
- gate margin (translation - nontranslation): `-7.887517`
- sign distance pos: `7.545518`
- sign distance neg: `30.817132`
- pos/neg sign ratio: `0.244848`
- curl separator feature: `3.069346`

Reading:
- the case is already strongly on the translation side
- the pre-veto sign is already positive
- the failure is the separator crossing into true positive translation
So the case reads as a **positive separator-overreach family**, not as a baseline leak and not as a sign-collapse family.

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
- guard triggers: `0` on seen, `0` on target

### N288 harder unseen-nuisance
- seen overall: `1.000`
- target overall: `1.000`
- target translation: `1.000`
- guard triggers: `0` on seen, `1` on target

## Guard activation
The guard activates exactly once:
- `N288 / seed 7 / translation_x_pos_mid_sharp`
- restores the sample from `rotation_z_pos` to `translation_x_pos`

## Remaining target errors after guard
None on the current `N288 harder unseen-nuisance` panel.

## Interpretation
- the `N288` positive separator-overreach family is **recoverable** under a single seen-scale-only positive translation-margin guard
- the guard stays fully silent on the carried-forward `N224 standard`, `N256 standard`, `N256 harder`, and `N288 standard` control panels
- under the current controlled triple
  - v47 `translation_margin_guard`
  - v48 `baseline_support_guard`
  - v50 `positive_translation_margin_guard`
  both `N288 standard` and the first `N288 harder unseen-nuisance` frontier become clean

## Governance status
This should be described as a **promising controlled candidate**, not as proof that unrestricted farther-scale generalization is solved.
The next honest pressure test is **N288 harder seed expansion or the next farther unseen scale without retuning any of the three guards**.
