# WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v121

## Recommended local entrypoint

Run:

```bash
python run_current_workspace_checks_v121.py
```

## What that command does

1. runs `run_current_workspace_checks_v120.py`
2. regenerates the v121 analysis JSON
3. validates the v121 output set
4. runs the representative full-core smoke subset plus the v121 audit test

## If you want broader coverage

### Collect the historical suite

```bash
PYTHONPATH=src pytest --collect-only -q tests
```

### Run the entire suite

```bash
PYTHONPATH=src pytest -q tests
```

Warning: v121 does not claim this full run is already clean. It only claims the suite is collectable and representative subsets have been executed.
