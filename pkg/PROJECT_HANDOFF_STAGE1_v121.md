# PROJECT_HANDOFF_STAGE1_v121

## Current status

- `v119` restored the full-core workspace as the migration root.
- `v120` formalized the coexistence rule: full-core retained, frozen-ledger branch allowed but subordinate.
- `v121` adds representative full-core execution evidence and test stratification.

## What v121 actually proves

- The historical test corpus is collectable as a unified suite.
- Representative full-core tests pass for build / tissue / readout / interface / protocol.
- Representative localized failures are documented rather than hidden.
- The current v116-v120 branch chain still runs on top of the restored full-core root.

## What v121 does not prove

- It does not claim the entire 266-test historical suite passes end-to-end.
- It does not claim all historical output-dependent atlas tests are immediately reproducible from the current package.

## Recommended next step

Use `v121` as the current migration root.
If you want deeper consolidation, the next sensible step is to either:

1. backfill missing historical output trees for output-dependent tests, or
2. separate those tests into an explicit extended-output tier.
