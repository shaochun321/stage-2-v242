# STAGE2 CONFIGURED BRANCH WITH ORIGIN GATE v159

## What this run does
This runner no longer emits a bare stage-2 result. It emits the branch result **plus** an origin-aware gate decision so that downstream use can distinguish between:
- branch outputs that are safe enough to promote,
- outputs that should only continue with an origin warning,
- outputs that must be held in the placeholder ledger because the origin switch mostly rewrites the upper representation.

## Summary
- stimuli evaluated: 3
- gate actions: {"allow_stage2_promotion": 1, "ledger_only_hold_promotion": 2}
- held stimuli: ['translation_x_pos', 'translation_x_neg_shell0_placeholder']
- warning stimuli: []

## Plain-language interpretation
The gate is doing one simple job: it stops the project from treating an origin-induced rewrite as if it were a new stage-2 fact. If a case is held, that means "do not promote this result upward yet; record it first and treat it as an origin-sensitive boundary." If a case is warned, that means "you may continue, but do not forget that the result depends noticeably on origin choice."
