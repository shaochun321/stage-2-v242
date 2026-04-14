# Project Structure and Execution Layers — Stage 1 v119

## Layer 1: core system layer
- `src/cell_sphere_core/...`
- tissue / aggregate / analysis subpackages
- interface bundle analysis module
- historical scripts and historical tests

This layer is the closest thing in the current materials to the project body: `cell_sphere_core`, interface bundles, and the earlier reader/body infrastructure.

## Layer 2: active branch audit layer
- `reader_baseline_quarter_step_local_basin_probing_v116.py`
- `reader_baseline_local_basin_breakpoint_localization_v117.py`
- `reader_baseline_breakpoint_stability_under_subgrid_perturbation_v118.py`
- paired `analyze_*.py`, `validate_*.py`, `test_*.py`

This layer is **not** the original body. It is a derived audit chain sitting on top of prior project state.

## Layer 3: migration and navigation layer
- `START_HERE_STAGE1_v119.md`
- `WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v119.md`
- `HISTORY_OPERATIONS_AND_BRANCH_NAVIGATION_STAGE1_v119.md`
- `PROJECT_HANDOFF_STAGE1_v119.md`
- `MANIFEST_v119.json`

## Root execution policy
- use the root of this package as the workspace root
- do not run from an old `ws/` wrapper
- prefer `run_current_workspace_checks_v119.py` for first boot
- historical full-suite runs should use `PYTHONPATH=src pytest -q tests`
