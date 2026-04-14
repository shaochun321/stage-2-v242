# STAGE1 Baseline-Only Bounded Runtime Adjustment Emulator v101 Report

## Status
- authoritative mainline: `v62 raw/process-only candidate`
- direct parent: `v100 narrow runtime-adjustment branches`
- Stage 2: closed
- this round stays appendix-only and isolates the baseline object

## What v101 actually did
v101 did not open a broader neural reader branch. It narrowed the runtime work further and asked a single question:

**Can baseline move beyond the old single cover window if the adjustment branch is made baseline-only and explicitly tuned to cover repair rather than rotation-style support bridging?**

## Hard results
### Reference from v100 baseline branch
- `phi_cover_ratio = 0.25`
- `semantic_error_ratio = 0.0`
- `support_exit_ratio = 0.75`
- stable cover windows = 1
- accepted = False

### v101 baseline-only bounded adjustment branch
- `phi_cover_ratio = 0.4`
- `semantic_error_ratio = 0.0`
- `support_exit_ratio = 0.6`
- stable cover windows = 2
- accepted = True

### Delta vs v100 baseline
- `phi_cover_gain_vs_v100 = 0.15`
- `support_exit_reduction_vs_v100 = 0.15`

## Cold reading
This round matters because the branch is no longer a one-window blip.

The v100 baseline branch proved that a positive cover window could appear. v101 shows that a baseline-only bounded emulator can turn that into a **two-window cover region** without creating new semantic miss. The tail is still there, so the object is not globally repaired, but the old reading "baseline cannot hold cover twice without semantic damage" is no longer true.

## Why the earlier asymmetry happened
The project history already pointed to a split failure geometry:
- baseline behaves like a **semantic-core cover** problem
- rotation early-soft behaves like a **support-continuity** problem

That is why rotation moved first in v100, while baseline needed a dedicated branch instead of a reused bridge logic.

## Governance boundary
This does **not** open Stage 2, and it does **not** justify an external seeing claim.
All internal pressure remains ledger-facing. No target label reward, external evaluator reward, or opaque rescue bonus is allowed.

## Default next step
**Do one baseline-only stress audit on anchor / competition perturbations, keep it appendix-only, and do not broaden to a multi-object branch yet.**
