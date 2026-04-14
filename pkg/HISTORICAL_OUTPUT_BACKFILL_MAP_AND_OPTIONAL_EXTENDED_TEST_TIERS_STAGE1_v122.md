
# HISTORICAL_OUTPUT_BACKFILL_MAP_AND_OPTIONAL_EXTENDED_TEST_TIERS_STAGE1_v122

## Why this file exists

The workspace now clearly separates three different reasons a test might not be in the always-run set:

1. It is already part of the required current workspace chain.
2. It executes against full-core code but has numeric expectation drift.
3. It depends on historical output roots that are not present in the migrated workspace.

## Practical rule

Do not treat category 3 as source-code failure.
Backfill the required output roots first, then rerun the dependent tests.
