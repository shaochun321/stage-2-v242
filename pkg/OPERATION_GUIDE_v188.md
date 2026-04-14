# OPERATION GUIDE v188

## What this package is

This is the baseline-complete downloadable workspace carrying the v176 thick baseline forward through v188.

v188 specifically adds **negative-branch readout anatomy** on top of v187.

## What changed in v188

Focus narrowed to:

- target case: `rotation_z_neg`
- target intervention: `vestibular_rotation_tangential_gain_cut`
- target question: which readout subcomponent breaks first?

Answer:

- `classification_margin` is the dominant readout fragility across both seed7 and seed8.

## Main files to open first

1. `STAGE1_NEGATIVE_BRANCH_READOUT_ANATOMY_v188.md`
2. `outputs/stage1_negative_branch_readout_anatomy_summary_v188.json`
3. `CURRENT_PROJECT_STATE_AND_HANDOFF_v188.md`

## How to rerun v188

From workspace root:

```bash
python scripts/run_stage1_negative_branch_readout_anatomy_v188.py
pytest -q tests/test_stage1_negative_branch_readout_anatomy_v188.py
```
