# Project structure and execution layers (v120)

## Layer 1: Full-core body
- `src/cell_sphere_core/`
- original analysis modules
- interface bundle and reader-side historical code
- historical/core test tree under `tests/`

## Layer 2: Frozen-ledger branch audits
- branch-local readers such as `reader_baseline_*`
- v116-v119 audit scripts and JSON outputs
- local-basin, breakpoint, and accepted-band branch analyses

## Layer 3: Audit and migration shell
- `START_HERE_*`
- migration and local repro guides
- handoff docs
- output file table
- manifests

## Rule
Layer 2 may depend on Layer 1 historically, but current branch reproduction may execute without rerunning Layer 1. That is allowed only because Layer 2 is narrated as a derived audit branch, not as the full project body.
