# STAGE1 HISTORICAL OUTPUT BACKFILL EXECUTION AUDIT V123 REPORT

## Bottom line

V123 does **not** say "all historical blocked tests are fixed".
It says something more precise and more useful:

1. `mirror_temporal_bundle_protocol_r2` has now been **regenerated from the current full-core workspace**.
2. `process_summary_repeatability_r1` and `process_summary_family_polarity_calibration_r1` have also been **regenerated** and their contracts pass.
3. `process_summary_translation_sign_source_audit_r1` is no longer missing as a directory, but its audit still infers `undetermined` and its contract fails.

So the remaining blockage is **not filesystem absence**. It is **semantic non-reproduction**.

## Audit verdict

- Atlas tier: **backfilled and green**
- Repeatability tier: **backfilled and contract-green**
- Translation-sign-source tier: **materially blocked by semantic non-reproduction**

## Contracts

- Repeatability: `{'passed': True, 'failures': []}`
- Polarity calibration: `{'passed': True, 'failures': [], 'warnings': []}`
- Translation sign source: `{'passed': False, 'failures': ['unable to isolate a dominant translation sign inversion source from existing summaries'], 'warnings': []}`

## Test execution

- `tests/test_process_summary_atlas.py` -> PASS
- `tests/test_process_summary_translation_sign_source_audit.py` -> FAIL

## Interpretation

The project is in a better position than V122 implied:
- One historical-output branch was genuinely missing and is now regenerated.
- Another branch can be regenerated structurally, but doing so under the current full-core world does **not** recreate the old source-level causal reading.

That means future migration guidance must distinguish:
- **missing historical outputs**
- **recomputable derived outputs**
- **historical semantic claims that do not automatically survive regeneration**
