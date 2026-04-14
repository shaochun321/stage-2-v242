# OPERATION GUIDE v184

## What this package is

This is the v184 continuing baseline package.
It keeps the thick v176-derived baseline structure, but only preserves key output artifacts for the new v184 step.

## Main new step in this package

- `scripts/run_stage1_controlled_split_multiseed_v184.py`
- `tests/test_stage1_controlled_split_multiseed_v184.py`

## Main result files

- `outputs/stage1_controlled_split_multiseed_v184/stage1_controlled_split_multiseed_report_v184.json`
- `outputs/stage1_controlled_split_multiseed_v184/stage1_controlled_split_multiseed_summary_v184.json`

Copies are also placed at the package root for convenience.

## Re-run

```bash
PYTHONPATH=src python scripts/run_stage1_controlled_split_multiseed_v184.py
```

## Test

```bash
PYTHONPATH=src pytest -q tests/test_stage1_controlled_split_multiseed_v184.py tests/test_build.py
```

## What to read first

1. `START_HERE_NEXT_WORKSPACE_v184.md`
2. `CURRENT_PROJECT_STATE_AND_HANDOFF_v184.md`
3. `STAGE1_CONTROLLED_SPLIT_MULTI_SEED_v184.md`
4. `stage1_controlled_split_multiseed_summary_v184.json`
