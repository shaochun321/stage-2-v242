# STAGE1_HISTORICAL_OUTPUT_BACKFILL_MAP_AND_OPTIONAL_EXTENDED_TEST_TIER_AUDIT_V122_REPORT

## Status

V122 does not add a new geometric claim. It hardens the re-anchored full-core workspace by mapping which historical tests are immediately runnable, which are blocked by missing historical output trees, and which fail due to threshold drift.

## Main result

- Historical suite collection remains **266 tests collected**.
- The migrated workspace still supports the required current chain and representative core smoke execution.
- The remaining extended-test blockers split into two clean categories:
  1. **historical-output-dependent** failures caused by missing output roots
  2. **threshold-sensitive** failures caused by numeric expectation drift

## Missing historical output roots

1. `outputs/mirror_temporal_bundle_protocol_r2`
   - Blocks: `tests/test_process_summary_atlas.py`
   - Required action: restore or regenerate the protocol output tree before atlas-reuse tests.

2. `outputs/process_summary_repeatability_r1`
   - Blocks: `tests/test_process_summary_translation_sign_source_audit.py`
   - Required action: restore or regenerate the repeatability output tree before source-audit tests.

## Threshold-sensitive failures

1. `test_step21_external_family_bias_and_signed_lineage_projections`
   - observed `0.3442467494582719 <= 0.3504945902385133`

2. `test_step21_propagation_tracks_preserve_transfer_smoothing_metadata`
   - observed `0.07966586442403144 > 0.03976730951954003 + 1e-06`

These execute against the full-core workspace and therefore indicate **expectation drift**, not missing files.

## Test tier reading

- **Tier 0**: current workspace required checks
- **Tier 1**: representative full-core smoke
- **Tier 2**: threshold-sensitive historical tests
- **Tier 3**: historical-output-dependent tests

## Conclusion

V122 makes the remaining extended-test gap auditable. The workspace is no longer in a state where failures are ambiguous. The next high-value move is to backfill the two missing historical output roots and only then revisit the threshold-sensitive lineage expectations.
