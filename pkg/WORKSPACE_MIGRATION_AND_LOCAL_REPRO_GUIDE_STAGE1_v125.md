# Workspace Migration and Local Repro Guide Stage1 v125

## Minimal current-chain command

```bash
python run_current_workspace_checks_v125.py
```

## v125 specific check

```bash
pytest -q test_v125_translation_sign_source_evidence_field_divergence_audit.py
```

## Notes

v125 depends on the regenerated output tree at:
- `outputs/process_summary_translation_sign_source_audit_r1/process_summary_translation_sign_source_audit.json`
- `outputs/process_summary_repeatability_r1/...`
- `outputs/process_summary_family_polarity_calibration_r1/...`
