# PROJECT HANDOFF STAGE1 v123

## What changed in v123

V123 executed the first real historical-output backfill attempt after the V122 map.

### Successfully backfilled
- `outputs/mirror_temporal_bundle_protocol_r2`
- `outputs/process_summary_repeatability_r1`
- `outputs/process_summary_family_polarity_calibration_r1`

### Not fully recovered semantically
- `outputs/process_summary_translation_sign_source_audit_r1`

This last tier is no longer blocked by a missing directory. It is blocked because the regenerated current-world outputs do not reproduce the historical claim `outer_shell_dominance_change`.

## What to run first

```bash
python run_current_workspace_checks_v123.py
```

## What this means for future migration

A future workspace should no longer treat all historical-output failures as the same class. There are now at least three classes:

1. missing output tree
2. regenerated and green
3. regenerated but semantically non-reproduced
