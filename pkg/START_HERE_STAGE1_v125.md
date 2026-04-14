# START HERE Stage1 v125

This workspace is a migratable full-core workspace with an active frozen-ledger / reader-audit branch history preserved beside the core code.

## Read first

1. `PROJECT_HANDOFF_STAGE1_v125.md`
2. `PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v125.md`
3. `WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v125.md`
4. `STAGE1_TRANSLATION_SIGN_SOURCE_EVIDENCE_FIELD_DIVERGENCE_AUDIT_V125_REPORT.md`

## Fast commands

Run current checks:

```bash
python run_current_workspace_checks_v125.py
```

Run the new v125 test:

```bash
pytest -q test_v125_translation_sign_source_evidence_field_divergence_audit.py
```
