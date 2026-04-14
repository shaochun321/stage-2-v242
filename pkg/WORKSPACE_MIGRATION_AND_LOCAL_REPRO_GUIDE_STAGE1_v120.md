# Workspace migration and local reproduction guide (v120)

## Recommended migration procedure
1. Unzip the full restart package into a fresh directory.
2. Treat that directory as the workspace root.
3. Run the quick branch check:
   ```bash
   python run_current_workspace_checks_v120.py
   ```
4. Run the broader core test collection:
   ```bash
   PYTHONPATH=src pytest --collect-only -q tests
   ```
5. Run selected core tests or the full suite as needed.

## Two valid operating styles

### Fast continuation
Use `python run_current_workspace_checks_v120.py`

### Full-core investigation
Use `PYTHONPATH=src pytest -q tests`

## Important migration rule
Do not strip `src/cell_sphere_core/`, `scripts/`, or `tests/` when creating future continuation bundles.
