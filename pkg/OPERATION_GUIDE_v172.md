# Operation Guide v172

## What v172 is
- A Stage-1 simulator-level intervention decomposition profile
- Continues the Stage-1 mainline implementation profile path
- Splits the mixed v171 tangential cut into cleaner intervention groups

## Key result
- `pure_tangential_support_cut` currently gives the strongest suppression of `shell_virtualization`
- `pure_outer_shear_cut` also suppresses interface transport, but more weakly
- `pure_tangential_damping_cut` is the least reliable and can partially rebound tangential motion

## Read first
- `STAGE1_INTERVENTION_DECOMPOSITION_v172.md`
- `stage1_intervention_decomposition_summary_v172.json`
- `DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v172.md`

## Run
```bash
PYTHONPATH=src python scripts/run_stage1_intervention_decomposition_v172.py
```
