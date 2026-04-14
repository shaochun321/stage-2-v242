# N288 separator overreach controlled study

This study isolates the first `N288` residual family diagnosed as **separator overreach into true translation** and tests a single seen-scale-only controlled guard.

## Why this study exists
The first beyond-N256 standard probe at `N288` produced one target error where a true `translation_x_neg_early_sharp` sample was overruled by the fixed bidirectional curl separator. The purpose of this study is to test whether that overreach can be suppressed **without** changing the mainline gate, without target-scale threshold search, and without polluting earlier clean farther-scale panels.

## Controlled guard
- name: `translation_margin_guard`
- applies only when:
  1. the fixed bidirectional separator would trigger
  2. the pre-veto prediction is already `translation_x_neg`
  3. `gate_margin_translation_minus_nontranslation <= -2.5`

## Seen-scale-only support
For the seen `translation_x_neg_early_sharp` family:
- sample count: `6`
- gate margin range: `[-5.658725, -2.844471]`
- negative-over-positive sign ratio range: `[0.064790, 0.515624]`

The guard threshold `-2.5` is a relaxed floor above the least-negative seen support margin and was not chosen from `N288` labels.

## Canonical overreach case
- scale: `288`
- seed: `7`
- case: `translation_x_neg_early_sharp`
- pre-veto prediction: `translation_x_neg`
- translation distance: `64.972864`
- nontranslation distance: `71.863430`
- gate margin (translation - nontranslation): `-6.890566`
- sign distance pos: `64.202681`
- sign distance neg: `29.021765`
- negative-over-positive sign ratio: `0.452034`
- curl separator feature: `3.057900`
- separator threshold: `2.805122`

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
- target overall: `0.950`
- target translation: `1.000`
- guard triggers: `0` on seen, `1` on target

## Guard activation
The guard activates exactly once:
- `N288 / seed 7 / translation_x_neg_early_sharp`
- restores the pre-veto translation interpretation

## Remaining target errors after guard
- `N288 / seed 8 / baseline -> translation_x_pos`

## Interpretation
- the N288 separator-overreach family is **recoverable** with a single seen-scale-only translation-margin guard
- the guard stays fully silent on the previously clean N224 and N256 control panels
- the N288 standard probe is not yet fully clean because the separate **baseline-edge leak** remains unresolved
- therefore this guard should be treated as a **promising controlled candidate**, not yet as a promoted farther-scale mainline rule
