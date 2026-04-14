# Stage-1 farther-scale N224 sign-asymmetry residual audit

This audit does **not** change the overview-first mainline, the bidirectional rotation separator, or the negative sign-aware fallback. It asks a narrower question: after the v34 harder seed-expansion run, is the remaining positive residual just the mirror image of the rescued negative residual?

## Selection discipline
- keep the overview-first mainline unchanged
- keep the farther-scale bidirectional rotation separator unchanged
- keep the negative sign-aware fallback unchanged
- do not add a mirrored positive fallback during the audit

## Audit anchor cases at N224 / seed 9
### Rescued negative case
- `translation_x_neg_early_soft`
- stage1 gate margin: `0.258797`
- neg/pos sign-distance ratio: `0.121763`
- curl: `0.338687`
- under the fixed negative fallback, this case is bridge-eligible and is correctly restored to `translation_x_neg`

### Remaining positive case
- `translation_x_pos_late_balanced`
- stage1 gate margin: `0.679445`
- pos/neg sign-distance ratio: `0.239155`
- curl: `0.338687`
- this case remains in `baseline`
- importantly, its stage1 spill is **larger** than the fixed negative bridge band and it sits outside seen `translation_x_pos_late_balanced` gate support

### Matched negative late-balanced control
- `translation_x_neg_late_balanced`
- stage1 gate margin: `-0.495495`
- neg/pos sign-distance ratio: `0.086918`
- this case stays cleanly in translation without any fallback

## Target-family sweeps at N224
### `translation_x_pos_late_balanced`
- 5 / 6 seeds remain clean translation cases
- only `seed 9` flips to `baseline`
- therefore the remaining positive residual is **isolated**, not a generic positive collapse

### `translation_x_neg_early_soft`
- 5 / 6 seeds remain clean translation cases on the mainline
- only `seed 9` spills into `baseline`
- the fixed negative fallback rescues exactly that one spill and nothing else

### `translation_x_neg_late_balanced`
- all 6 seeds remain translation cases without fallback
- therefore the emerging asymmetry is not “all late-balanced negatives are collapsing”

## Seen-support comparison
### Seen `translation_x_pos_late_balanced` support
- seen gate-margin range: `-4.297000` to `-0.269450`
- the remaining positive residual has gate margin `0.679445`
- this places the residual **outside** seen positive late-balanced support

### Seen `translation_x_neg_early_soft` support
- seen gate-margin range: `-6.388917` to `-1.875751`
- the rescued negative spill stays close enough to the fixed negative bridge conditions to be treated as a controlled spill

### Seen baseline with positive sign preference
- count: `4`
- seen gate-margin range: `1.985593` to `8.277715`
- this means the seen set already contains baseline states that look positive in sign space, which makes a mirrored positive fallback governance-sensitive

## White-box interpretation
- the rescued negative residual and the remaining positive residual are **not** mirror images of each other
- the negative case is a narrow bridge-eligible spill with strong negative sign coherence
- the positive case is an isolated `translation_x_pos_late_balanced` gate-basis miss that exits seen positive late-balanced support more substantially
- therefore the current evidence does **not** justify inventing a mirrored positive fallback family

## Governance outcome
- keep the overview-first mainline unchanged
- keep the bidirectional rotation separator unchanged
- keep the negative sign-aware fallback as a controlled fallback layer only
- do **not** mirror it into a positive fallback yet
- the next honest task is a **white-box `translation_x_pos_late_balanced` residual audit** or a **richer temporal / trace gate-basis study** rather than threshold multiplication
