# START_HERE_STAGE1_v121

## What this package is

This is the current **migration root** for the Stage-1 workspace.
It contains:

1. the **full-core workspace** (`src/cell_sphere_core`, `scripts`, `tests`, historical `outputs`),
2. the **current frozen-ledger branch chain** (v116-v120),
3. the **v121 representative execution and test stratification audit**.

## First commands to run locally

```bash
python run_current_workspace_checks_v121.py
```

If you want the currently recommended migration check only, run that command first.

## What v121 adds

- Confirms the historical test corpus is collectable as a unified suite.
- Runs a representative subset of full-core tests.
- Records representative localized failures instead of pretending the whole historical suite already passes.

## Core reading order

1. `PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v121.md`
2. `STAGE1_FULL_CORE_REPRESENTATIVE_EXECUTION_AND_TEST_STRATIFICATION_AUDIT_V121_REPORT.md`
3. `PROJECT_HANDOFF_STAGE1_v121.md`
4. `WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v121.md`
