# Stage 1 Baseline Competition-Gate Decoupling Micro-Branch v104 Report

## Status

v104 continues the baseline-only line from v101-v103. The goal is narrow: test whether the remaining hard-wall failure is primarily a competition-gate coupling problem.

## Result

This round is the first bounded hard-wall acceptance for baseline.

- v103 hard wall: phi_cover = 0.2, semantic_error = 0.2, support_exit = 0.6, stable windows = 1, accepted = false
- v104 hard wall: phi_cover = 0.4, semantic_error = 0.0, support_exit = 0.6, stable windows = 2, accepted = true

## Reading

Competition-gate decoupling removes the last semantic collision left after separator tightening. It does **not** reduce support_exit yet. So the branch should be read as a bounded hard-wall recovery, not as full global baseline repair.

## Governance

- authoritative mainline remains v62 raw/process-only candidate
- Stage 2 remains closed
- no target-label injection, no external reward shaping, no opaque rescue objective

## Next default step

Stress-audit the accepted hard-wall micro-branch across nearby competition variants while keeping Stage 2 closed.
