# OPERATION GUIDE v186

## What changed
v186 adds a branch-specific downstream hardening split on top of the v184 multiseed controlled split.
It does **not** ask who the direct driver is. That was already fixed in v184.
It asks:
- which rotation branch is more fragile overall,
- which branch fails first in readout shell virtualization,
- which branch fails first in interface protocol transport.

## Main script
```bash
PYTHONPATH=src python scripts/run_stage1_positive_negative_branch_split_v186.py
```

## Main outputs
- `outputs/stage1_positive_negative_branch_split_v186/stage1_positive_negative_branch_split_report_v186.json`
- `outputs/stage1_positive_negative_branch_split_v186/stage1_positive_negative_branch_split_summary_v186.json`
- `STAGE1_POSITIVE_NEGATIVE_BRANCH_SPLIT_v186.md`

## Test
```bash
pytest -q tests/test_stage1_positive_negative_branch_split_v186.py
```
