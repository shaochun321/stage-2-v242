# Workspace Migration and Local Reproduction Guide — Stage 1 v119

## Recommended migration procedure
1. Extract `cell_sphere_core_stage1_restart_full_v119.zip` into a **new clean directory**.
2. Enter the extracted root.
3. Run:

```bash
python run_current_workspace_checks_v119.py
```

4. If that passes, optionally run the whole historical suite:

```bash
PYTHONPATH=src pytest -q tests
```

## Local commands
### Current branch chain
```bash
python analyze_v116_baseline_quarter_step_local_basin_probing_audit.py
python analyze_v117_baseline_local_basin_breakpoint_localization_audit.py
python analyze_v118_baseline_breakpoint_stability_under_subgrid_perturbation_audit.py
python validate_v116_outputs.py
python validate_v117_outputs.py
python validate_v118_outputs.py
PYTHONPATH=src pytest -q tests/test_v116_baseline_quarter_step_local_basin_probing_audit.py tests/test_v117_baseline_local_basin_breakpoint_localization_audit.py tests/test_v118_baseline_breakpoint_stability_under_subgrid_perturbation_audit.py tests/test_v119_full_core_reanchor.py
```

### Historical full suite
```bash
PYTHONPATH=src pytest -q tests
```

## Honest scope note
This package restores the **full-core code tree** and current branch chain into one root. It does **not** claim that every historical experiment was rerun in this session; it claims that the code, tests, scripts, and outputs needed for migration and further work are present in one anchored workspace.
