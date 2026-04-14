
# START_HERE_STAGE1_v122

## What this package is

This is the current migration root for the Stage-1 workspace.
It contains:
- full-core source tree (`src/cell_sphere_core/...`)
- historical scripts/tests/outputs that survived re-anchoring
- current branch audit chain (v116-v122)
- workspace migration and reproduction guides

## First commands

Run current required checks:

```bash
python run_current_workspace_checks_v121.py
```

Run representative full-core smoke:

```bash
python run_representative_full_core_smoke_v121.py
```

Run the new v122 audit:

```bash
python analyze_v122_historical_output_backfill_map_and_optional_extended_test_tier_audit.py
python validate_v122_outputs.py
pytest -q tests/test_v122_historical_output_backfill_map_and_optional_extended_test_tier_audit.py
```

## How to read current status

- Tier 0: required current workspace chain
- Tier 1: representative full-core smoke
- Tier 2: threshold-sensitive historical tests
- Tier 3: historical-output-dependent tests

Do not narrate Tier 2 or Tier 3 as full-core breakage before reading the v122 report.
