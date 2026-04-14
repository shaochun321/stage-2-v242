# START HERE — Stage 1 v119 Full-Core Reanchor

## What this package is
This package is a **full-core reanchored workspace**.
It is intended to be the new migration base for future workspaces and local runs.

It contains three layers in one root:
1. **Core layer**: `src/cell_sphere_core/...` and the historical scripts/tests/outputs base restored from v115.
2. **Active branch layer**: the v116-v118 baseline-basin audit chain reattached at the root.
3. **Audit/document layer**: handoff, manifest, local repro guide, history navigation, and versioned reports.

## What to run first
From the workspace root:

```bash
python run_current_workspace_checks_v119.py
```

That command performs:
- core smoke import checks
- v116, v117, v118 validators
- v116, v117, v118 current-branch tests
- v119 structural test

## What this package can honestly reproduce
- current branch analysis / validation / tests for v116-v118
- the presence and importability of the restored `cell_sphere_core` / interface bundle code tree
- the historical full test suite is included and runnable locally, but it was **not fully rerun in this session**

## What changed vs v118
- removed misleading `ws/`-as-root packaging
- restored full core from v115
- cross-checked existence of full-core structure against v88
- reattached current branch chain on the restored root
- added explicit structure and migration docs
