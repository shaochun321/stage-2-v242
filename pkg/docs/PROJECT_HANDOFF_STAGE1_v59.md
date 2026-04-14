# PROJECT HANDOFF — STAGE 1 (v59)

## Current authoritative status
- mainline architecture: **overview-first**
- fixed farther-scale stack: **v59 stack**
- `ATLAS-R7` remains a **recoverable controlled family** via `positive_guard_overreach_restore`
- `ATLAS-R8` is now a **recoverable controlled family** via `negative_trace_basis_bridge`
- `N288 harder` phase-2 target seeds `17-24` are now **fully clean** under the fixed v59 stack
- the new bridge stayed silent on seen rows in fresh raw validation; a consolidated fresh replay of the earlier broader `N288 harder` seeds `7-16` under the v59 stack has **not yet** been rerun

## What v59 actually did
v59 regenerated the authoritative raw panels from source and then performed the required raw validation for `ATLAS-R8`.
The workflow was:
- rebuild the seen raw panel `N64/N96/N128`, seeds `7,8`
- rebuild the `N288 harder` phase-2 raw target panel, seeds `17-24`
- replay the carried-forward `v57` raw validation on the rebuilt data to verify panel reproduction
- add `negative_trace_basis_bridge` exactly as defined in `v58`
- rerun the raw validation on the rebuilt phase-2 panel with no global retuning

## What v59 established
- rebuilt-panel `v57` replay reproduces the known boundary exactly: seen `1.000 / 1.000`, target `0.988 / 0.979`, sole error `seed 21 / translation_x_neg_early_soft -> baseline`
- under the fixed `v59` stack, seen remains `1.000 / 1.000`
- under the fixed `v59` stack, phase-2 target seeds `17-24` reach `1.000 / 1.000`
- `negative_trace_basis_bridge` activates exactly once: `N288 / seed 21 / translation_x_neg_early_soft`
- `ATLAS-R8` therefore upgrades from **candidate-defined narrow family** to **recoverable controlled family** on the phase-2 target panel

## Current honest boundary
This is a **raw validation of the phase-2 target panel**, not yet a consolidated fresh rerun of the full earlier-plus-phase2 `N288 harder` target set under the v59 stack.
The project should therefore **not** narrate v59 as unrestricted farther-scale closure.
The new bridge remains a **readout-side compensator**.
Its success is useful evidence of structured recoverability, but it is not proof that compensation is unnecessary.
Separate from this report, the project still has an unresolved **measurement / overview provenance** question that is not answered by score closure alone.

## Authoritative next task
**Run a consolidated fresh raw replay of the full `N288 harder` target family (seeds `7-24`) under the fixed v59 stack with no retuning.**
If that replay stays clean, freeze the `N288 harder` line and then move to a Stage-1.5 **measurement / overview provenance audit** before introducing heavier Stage-2 hypotheses.
