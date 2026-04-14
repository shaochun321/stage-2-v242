# Project Handoff Stage1 v101

## Current status
- authoritative mainline: `v62 raw/process-only candidate`
- current continuation branch: `v101 baseline-only bounded runtime adjustment emulator`
- Stage 2: closed

## What changed in v101
- v101 isolates `baseline-shell` as a standalone runtime object
- the new baseline-only branch creates a **two-window cover region**
- no new semantic miss is introduced
- support-exit tail still exists, so the object is improved but not globally resolved

## Quantitative change vs v100 baseline
- `phi_cover_gain_vs_v100 = 0.15`
- `support_exit_reduction_vs_v100 = 0.15`
- stable cover windows = 2
- accepted = True

## Why the project got into this asymmetry
- rotation was support-bridge limited
- baseline was semantic-core cover limited
- therefore rotation could move first under a bridge branch, while baseline needed its own bounded repair logic

## Default next step
Keep the branch narrow. Run one anchor/competition stress audit for baseline only.
