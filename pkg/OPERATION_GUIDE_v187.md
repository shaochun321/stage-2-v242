# OPERATION GUIDE v187

## Primary artifact
Read first:
- `STAGE1_NEGATIVE_BRANCH_SEEDFLIP_v187.md`

## Key outputs
- `stage1_negative_branch_seedflip_summary_v187.json`
- `stage1_negative_branch_seedflip_report_v187.json`

## Re-run
From workspace root:

```bash
PYTHONPATH=src python scripts/run_stage1_negative_branch_seedflip_v187.py
pytest -q tests/test_stage1_negative_branch_seedflip_v187.py
```

## What v187 is for
v187 is a focused follow-up to v186.
It does **not** redo the full panel.
It only isolates the negative rotation branch and its seed-sensitive downstream failure-layer flip.
