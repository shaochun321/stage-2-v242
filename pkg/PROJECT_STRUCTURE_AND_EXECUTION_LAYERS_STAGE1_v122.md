
# PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v122

## Execution layers

### Layer 1: Full-core source
- `src/cell_sphere_core/...`
- original scripts under `scripts/`
- historical tests under `tests/`

### Layer 2: Current branch audit chain
- v116 quarter-step basin probing
- v117 breakpoint localization
- v118 breakpoint stability under sub-grid perturbation
- v119 full-core re-anchor
- v120 frozen-ledger branch rationale
- v121 representative full-core execution audit
- v122 historical-output backfill map / optional extended test tiers

### Layer 3: Docs and migration
- `START_HERE_STAGE1_v122.md`
- `WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v121.md`
- `PROJECT_HANDOFF_STAGE1_v122.md`
- `OUTPUT_FILE_TABLE_v122_BILINGUAL.md`

## Important boundary

The current workspace supports both:
- full-core execution
- frozen-ledger branch audits

But the frozen-ledger branch remains subordinate and does not replace full-core execution.
