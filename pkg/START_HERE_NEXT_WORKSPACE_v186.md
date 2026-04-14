# START HERE NEXT WORKSPACE v186

1. Unzip the v186 baseline-complete-downloadable package.
2. Read `CURRENT_PROJECT_STATE_AND_HANDOFF_v186.md`.
3. Read `STAGE1_POSITIVE_NEGATIVE_BRANCH_SPLIT_v186.md`.
4. Inspect `stage1_positive_negative_branch_split_summary_v186.json`.
5. Run:
   - `PYTHONPATH=src python scripts/run_stage1_positive_negative_branch_split_v186.py`
   - `pytest -q tests/test_stage1_positive_negative_branch_split_v186.py`

## If continuing immediately
The next target is not a larger panel.
The next target is a deeper split of `rotation_z_neg`, because that branch shows seed-sensitive layer-flip behavior.
