# Stage-1 farther-scale N224 harder unseen-nuisance sign-aware gate-fallback seed-expansion candidate

This stress test keeps the **v32 sign-aware fallback unchanged** and broadens the N224 harder unseen-nuisance target seed set to `7,8,9,10,11,12`.

## Selection discipline
- keep the overview-first mainline unchanged
- keep the farther-scale bidirectional rotation separator unchanged
- keep the v32 sign-aware fallback thresholds unchanged
- no target-scale tuning and no harder-panel reselection

## Fixed fallback conditions
- stage2 class must be `baseline`
- curl must satisfy `hhd_curl_energy_peak_abs <= 2.805121620763944`
- neg/pos sign-distance ratio must satisfy `<= 0.402402997388426`
- gate margin `(translation_distance - nontranslation_distance)` must satisfy `<= 0.384507891024028`
- sign must prefer `translation_x_neg`

## Results
- seen-scale overall: `1.000`
- seen-scale translation: `1.000`
- N224 overall: `0.983`
- N224 translation: `0.972`

## Seen fallback activations
- none

## Target fallback activations
- N224 seed 9 `translation_x_neg_early_soft` rescued from baseline to `translation_x_neg` (gate margin=0.258797, neg/pos ratio=0.121763, curl=0.338687)

## Remaining target errors
- N224 seed 9 `translation_x_pos_late_balanced`: predicted `baseline` vs label `translation_x_pos`

## Interpretation
- If the carried-forward fallback still triggers sparsely and leaves seen-scale behavior untouched, it behaves more like a controlled farther-scale recovery layer than a new patch stack.
- If new errors or widespread activations appear under seed expansion, the fallback should not be promoted further and the route should pivot toward richer gate basis / trace-aware studies instead of threshold multiplication.
