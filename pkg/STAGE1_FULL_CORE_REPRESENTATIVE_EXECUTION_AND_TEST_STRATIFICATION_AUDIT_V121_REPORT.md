# STAGE1_FULL_CORE_REPRESENTATIVE_EXECUTION_AND_TEST_STRATIFICATION_AUDIT_V121_REPORT

## Main reading

- Collected test corpus: **278**
- Category counts: `{"atlas_process_audit": 72, "other_core": 17, "core_execution": 60, "branch_audit": 129}`
- Representative passing core subset: **5/5 files passed**
- Representative localized failures: **3/3 files failed, reasons localized**

## Representative passing core subset

- `tests/test_build.py` -> rc=0; 1 passed in 4.23s
- `tests/test_tissue.py` -> rc=0; 1 passed in 4.98s
- `tests/test_step17_readout.py` -> rc=0; 2 passed in 13.91s
- `tests/test_step18_interface.py` -> rc=0; 2 passed in 13.54s
- `tests/test_step19_protocol.py` -> rc=0; 1 passed in 16.14s

## Representative localized failures

- `tests/test_step21_lineages.py` -> rc=1; 2 failed, 1 passed in 28.26s
  - excerpt: `assert 0.3442467494582719 > 0.3504945902385133 ; lineage projection threshold drift`
- `tests/test_process_summary_atlas.py` -> rc=1; 2 failed in 3.58s
  - excerpt: `FileNotFoundError: outputs/mirror_temporal_bundle_protocol_r2/... missing`
- `tests/test_process_summary_translation_sign_source_audit.py` -> rc=1; 1 failed in 2.80s
  - excerpt: `FileNotFoundError: outputs/process_summary_repeatability_r1 missing`

## Cold conclusion

v121 does **not** claim that the entire historical test corpus passes end-to-end. It claims three narrower things:

1. the full-core workspace is structurally back,
2. the historical suite is collectable as a unified corpus,
3. representative core execution passes exist and representative failures are localized enough to classify rather than diffuse enough to invalidate the re-anchor.
