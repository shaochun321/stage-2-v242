# STAGE1 Narrow Runtime Adjustment Branches v100 Report

## Status
- Mainline reference remains `v62 raw/process-only candidate`
- Direct parent is `v99 bounded runtime emulator`
- Stage 2 remains closed
- This round stays appendix-only and focuses on narrow runtime-adjustment branches

## What v100 actually did
This round pushed the two v99 runtime objects one step forward without opening Stage 2.

1. A **baseline cover-repair branch** tried to lift `baseline-shell` above the old `phi_cover = 0.0` ceiling.
2. A **rotation support-bridge branch** tried to push `rotation_z_pos_early_soft` beyond the old strict `+0.25 / -0.25` boundary.

## Hard results
### Baseline cover-repair branch
- `phi_cover_ratio = 0.25`
- `semantic_error_ratio = 0.0`
- `support_exit_ratio = 0.75`
- stable cover windows = 1
- accepted = False

Reading: branch creates the first positive cover window for baseline, but only one such window appears and the support-exit tail remains long

### Rotation support-bridge branch
- `phi_cover_ratio = 0.5`
- `semantic_error_ratio = 0.0`
- `support_exit_ratio = 0.5`
- persistent cover windows = 2
- accepted = True

Reading: branch lifts rotation early-soft from the old strict boundary to two stable cover windows without adding semantic miss

## Cold interpretation
The important result is asymmetry.

- `baseline-shell` is no longer stuck at pure zero-cover, but it is still not stable. The branch creates the **first positive cover window** and removes the old semantic-miss window, yet the long support-exit tail remains.
- `rotation_z_pos_early_soft` now has a **locally acceptable narrow branch**: the support bridge yields two cover windows and no new semantic miss while Stage 2 stays closed.

## Governance boundary
This does **not** mean the project has become a full neural system, and it does **not** justify opening Stage 2.
Self-supervision remains restricted to internal ledger-facing losses. No target label reward, external evaluator reward, or opaque rescue objective is allowed.

## Default next step
The default next step is narrower than v100 itself:

**build one bounded runtime-adjustment emulator for baseline only, with the goal of turning the single cover window into a stable multi-window cover region without target-aware rescue.**
