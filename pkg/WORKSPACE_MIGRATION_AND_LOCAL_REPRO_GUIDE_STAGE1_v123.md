# WORKSPACE MIGRATION AND LOCAL REPRO GUIDE STAGE1 v123

## Current safest entrypoint

```bash
python run_current_workspace_checks_v123.py
```

## Optional historical backfill checks

```bash
PYTHONPATH=src pytest -q tests/test_process_summary_atlas.py
PYTHONPATH=src pytest -q tests/test_process_summary_translation_sign_source_audit.py
```

Expected at V123:
- atlas test passes
- translation sign source audit still fails semantically
