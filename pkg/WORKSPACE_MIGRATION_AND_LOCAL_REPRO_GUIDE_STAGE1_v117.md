# Workspace Migration and Local Repro Guide Stage1 v117

## Purpose

This package is meant to be moveable across workspaces. It is not only a report archive. It contains enough files to rerun the current branch analysis, validations, and tests locally.

## Directory layout

- `docs/`: report copies
- `outputs/`: analysis JSON copies
- `scripts/`: runnable scripts
- `src/`: source modules
- `tests/`: pytest tests for the current packaged branch line
- `ws/`: top-level workspace snapshot

## Quick local repro

From the extracted root directory, run:

```bash
python analyze_v116_baseline_quarter_step_local_basin_probing_audit.py
python analyze_v117_baseline_local_basin_breakpoint_localization_audit.py
python validate_v116_outputs.py
python validate_v117_outputs.py
pytest -q tests
```

## One-command check

```bash
python run_current_workspace_checks_v117.py
```

## Notes

- The v116 scripts/tests were patched to prefer the local extracted directory and only fall back to `/mnt/data` when needed.
- The v117 scripts are path-local by default.
- The package is designed to reproduce the current analysis JSON and current packaged tests, and to preserve branch navigation for migration.
