# Project Handoff Stage1 v100

## Current status
- authoritative mainline: `v62 raw/process-only candidate`
- current continuation branch: `v100 narrow runtime-adjustment branches`
- Stage 2: closed

## What changed in v100
- baseline now has a **first positive cover window** through a narrow runtime-adjustment branch
- rotation early-soft now has a **support-bridge branch** with two cover windows and no new semantic miss

## What did not change
- baseline is still unresolved
- no external hard axis was opened
- no claim of external seeing is allowed
- no silent promotion to mainline

## Accepted and non-accepted branches
- baseline cover-repair branch: accepted = False
- rotation support-bridge branch: accepted = True

## Default next step
Continue with a single bounded baseline adjustment emulator and keep all work appendix-only.
