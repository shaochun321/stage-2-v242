# STAGE2 CONFIGURED BRANCH WITH ORIGIN GATE v159

This version stops emitting a naked stage-2 configured-branch result. The branch runner now appends an origin-aware promotion decision to every stage-2 stimulus result.

## What changed
- Keep the existing configured-branch simulation.
- Map each stage-2 stimulus to the closest audited full-core case.
- Pull the worst matching origin gate action for that case.
- Attach the decision directly to the stage-2 result as `origin_gate`.

## Why this matters in plain language
Before v159, the system could tell us that an origin switch rewrote the upper representation, but the stage-2 branch runner still produced outputs as if they were immediately promotable.

After v159, the runner produces a second answer alongside the raw branch result:
- **Can this result be promoted upward?**
- **Does it only deserve a warning?**
- **Must it be frozen into placeholder-ledger handling first?**

This is a practical brake. It means the project no longer relies on human memory alone to remember that some stage-2 outputs are mostly origin-induced rewrites rather than new structural facts.

## What to look for
For each stimulus result, inspect:
- `origin_gate.gate_action`
- `origin_gate.allow_stage2_promotion`
- `origin_gate.require_placeholder_ledger`
- `origin_gate.require_manual_review`

## Expected behavior with the current audited cases
- `translation_x_neg_shell0_placeholder` should be held for placeholder-ledger handling.
- `translation_x_pos` should typically continue with an origin warning.
- `baseline` should pass because no adverse origin-gate case is mapped to it.
