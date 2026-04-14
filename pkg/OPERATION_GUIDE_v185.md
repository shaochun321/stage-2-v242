# OPERATION GUIDE v185

## Main package purpose

This package keeps the v176 thick baseline and adds v185 downstream hardening decomposition on top of the existing v179-v184 work.

## Minimal workflow

1. Review `CURRENT_PROJECT_STATE_AND_HANDOFF_v185.md`
2. Review `STAGE1_DOWNSTREAM_HARDENING_DECOMPOSITION_v185.md`
3. Inspect `stage1_downstream_hardening_decomposition_summary_v185.json`
4. Run the v185 script if you want to regenerate the decomposition output

## Command

```bash
PYTHONPATH=src python scripts/run_stage1_downstream_hardening_decomposition_v185.py
pytest -q tests/test_stage1_downstream_hardening_decomposition_v185.py
```
