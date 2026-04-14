# OPERATION GUIDE v192

## Main new result
Read `STAGE1_SHELL0_N384_PROFILE_v192.md` first.

## Re-run command
```bash
cd v125_unified_r12_workspace
PYTHONPATH=src python scripts/run_stage1_shell0_n384_profile_v192.py --outdir outputs/stage1_shell0_n384_profile_v192
```

## Verification
```bash
pytest -q tests/test_stage1_shell0_n384_profile_v192.py
```
