# Stage 1 Full-Core Reanchor — v119

## Executive reading
v119 restores the project from a branch-audit-only packaging mode back to a full-core workspace mode.

The package uses:
- v115 as the primary full-core base
- v88 as a historical full-core cross-check
- v118 as the active branch-chain overlay source

## Main result
The resulting root contains:
- `src/cell_sphere_core/...`
- `scripts/`
- `tests/`
- `outputs/`
- the active v116-v118 branch analysis chain
- explicit migration and structure documentation

## Honest status
This session validated the restored core presence and the current branch chain on top of it.
It did not fully rerun every historical test in `tests/`.

## Why this matters
Future migration should now happen from v119 rather than from v118.

## Validation in this session
- core smoke import: passed
- current branch chain validators v116-v119: passed
- current branch chain tests v116-v119: 24 passed
- full historical suite collection: 254 tests collected cleanly
- full historical suite execution: included in workspace, not fully rerun in this session
