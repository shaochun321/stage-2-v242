# START HERE — Stage 1 v120

This package is the current **migration-ready full-core workspace**.

## What this package contains

- The **full-core repository layer** under `src/cell_sphere_core/`
- Historical/core scripts and tests
- Current frozen-ledger branch audits from v116-v119
- Navigation, handoff, and local reproduction guides

## What this package does NOT claim

- It does not claim to be a lossless mirror of every historical raw run.
- It does not claim that frozen-ledger branch mode replaces full-core mode.

## Use one of two modes

### 1. Frozen-ledger branch mode
Use when you want to reproduce the current branch conclusions quickly.

```bash
python run_current_workspace_checks_v120.py
```

### 2. Full-core mode
Use when you want to inspect or execute the original body of the project.

```bash
PYTHONPATH=src pytest -q tests
```

## Read next

1. `PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v120.md`
2. `FROZEN_LEDGER_BRANCH_RATIONALE_AND_OPERATION_MODES_STAGE1_v120.md`
3. `WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v120.md`
4. `PROJECT_HANDOFF_STAGE1_v120.md`
