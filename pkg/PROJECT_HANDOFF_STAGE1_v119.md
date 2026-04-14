# Project Handoff — Stage 1 v119 Full-Core Reanchor

## Current role of v119
v119 is a **structural correction release**.
It restores the full `cell_sphere_core` base and reattaches the currently active baseline-basin branch chain.

## Key correction
Recent packages could reproduce branch reports and tests, but not honestly stand as a full-core workspace. v119 fixes that by using v115 as the core base and v88 as a cross-check.

## What is validated in this session
- core code tree present
- interface bundle module present
- v116-v118 current branch chain present
- current branch tests for v116-v118 pass on the restored root
- v119 structural test passes

## What is included but not fully rerun in this session
- the full historical test suite under `tests/`
- the historical scripts and outputs under `scripts/` and `outputs/`

## Immediate recommendation
Use v119 as the new migration base. Do not continue from v118 as a root workspace.
