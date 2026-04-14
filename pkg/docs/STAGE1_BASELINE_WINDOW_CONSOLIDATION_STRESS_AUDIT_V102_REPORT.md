# STAGE1 Baseline Window Consolidation Stress Audit v102 Report

## Status
- authoritative mainline: `v62 raw/process-only candidate`
- direct parent: `v101 baseline-only bounded runtime adjustment emulator`
- Stage 2: closed
- this round stays appendix-only and asks whether the v101 cover region is real or only accidental

## What v102 actually did
v102 did not broaden back to a multi-object reader branch.
It kept the object narrow and pressed on one question:

**If we apply bounded anchor / competition / temporal stress around the v101 baseline branch, do the two cover windows still hold?**

## Reference from v101
- `phi_cover_ratio = 0.4`
- `semantic_error_ratio = 0.0`
- `support_exit_ratio = 0.6`
- stable cover windows = 2
- accepted = True

## Stress audit summary
- mild scenarios accepted = 5 / 5
- mild mean `phi_cover_ratio` = 0.4
- mild mean `support_exit_ratio` = 0.6
- mild minimum stable cover windows = 2
- semantic miss in mild scenarios = False
- hard wall `phi_cover_ratio` = 0.0
- hard wall stable cover windows = 0
- hard wall accepted = False
- consolidation status = `real_but_fragile`

## Cold reading
The v101 baseline windows are **not a coincidence**.
They survive a bounded set of mild stresses and stay free of semantic miss.
But they also **do not generalize indefinitely**: a hard competition wall collapses the cover region and brings semantic miss back.

So the honest reading is:
**the consolidation is real, but still fragile.**

## Why this matters
This is the first time baseline can be described this cleanly:
- earlier: no positive cover window
- v100: one positive window
- v101: two stable windows
- v102: those two windows survive mild stress, but not a hard wall

That makes baseline a genuine object with a measurable stability band instead of a one-off artifact.

## Governance boundary
This still does **not** open Stage 2.
No target-aware rescue, external reward, or opaque bonus term is allowed.
Everything remains ledger-facing and appendix-only.

## Default next step
**Do one baseline-only semantic separator tightening branch, keep Stage 2 closed, and do not broaden back to multi-object runtime work yet.**
