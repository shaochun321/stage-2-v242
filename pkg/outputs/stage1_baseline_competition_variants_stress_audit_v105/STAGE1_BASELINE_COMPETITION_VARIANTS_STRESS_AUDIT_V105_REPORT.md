# Stage 1 Baseline Competition Variants Stress Audit v105 Report

## Status

v105 continues the accepted baseline-only hard-wall micro-branch from v104. The goal is narrow: test whether the accepted competition-gate decoupling branch is a one-point accident or a narrow locally robust band.

## Result

This round confirms a narrow local robustness band rather than a one-point accident.

- accepted nearby competition shifts: 0.24, 0.26, 0.28, 0.30
- first rejected nearby competition shift: 0.32
- accepted count: 4 / 5
- semantic-clean accepted count: 4 / 4
- support_exit plateau inside accepted band: 0.4 to 0.6

## Reading

Competition-gate decoupling remains valid across a narrow nearby neighborhood, so v104 was not a one-off. But the local band is still support-heavy: support_exit stays elevated even when semantic_miss is gone.

## Governance

- authoritative mainline remains v62 raw/process-only candidate
- Stage 2 remains closed
- no target-label injection, no external reward shaping, no opaque rescue objective

## Next default step

Within the accepted local robustness band, do one baseline-only support-exit shrink micro-branch while keeping Stage 2 closed.
