# STAGE2 ENVELOPE OVER STAGE1 PROJECTION SKELETON v154

## What was built
This build adds a continuous envelope layer **outside** the original Stage-1 projection skeleton instead of replacing it.

New code:
- `src/cell_sphere_core/stage2/envelope.py`
- `scripts/run_stage2_envelope_over_projection_skeleton_v154.py`
- `tests/test_stage2_envelope_over_projection_skeleton_v154.py`

The envelope layer reads the existing Stage-1 chain outputs:
- process trace
- readout trace
- mirror interface trace

and computes a continuous shell-envelope representation:
- discrete shell mass
- smoothed shell mass
- discrete shell centroid
- smoothed shell centroid
- shell entropy
- shell sharpness
- envelope density
- cross-shell drift
- alignment gap

## Why this structure
The purpose is to preserve the original projection / shell / sector skeleton as the **inner comparator** while adding a smoother outer representation that can tolerate origin and shell-boundary changes better.

This is a "keep the skeleton, add an envelope" design, not a replacement neural shell.

## Real build/test status
Executed:
- `PYTHONPATH=src pytest -q tests/test_stage2_branch_smoke_v145.py tests/test_stage2_configured_branch_v146.py tests/test_stage2_lineage_map_v147.py tests/test_stage2_envelope_over_projection_skeleton_v154.py`
- `PYTHONPATH=src python scripts/run_stage2_envelope_over_projection_skeleton_v154.py --scales 55,384 --outdir outputs/stage2_envelope_over_projection_skeleton_v154`

Observed test result:
- `11 passed`

## Key runtime observations
### Scale 55
- `translation_x_pos`: process=`rotation`, readout=`rotation`, interface=`translation`
- `translation_x_neg`: process=`translation`, readout=`translation`, interface=`translation`

This shows the small-scale regime is still unstable enough that the old projection skeleton can mis-organize one translation case.

### Scale 384
- `translation_x_pos`: process=`translation`, readout=`translation`, interface=`translation`
- `translation_x_neg`: process=`translation`, readout=`translation`, interface=`translation`

This shows the larger regime preserves the original process better and is a better base for the envelope layer.

### Envelope metrics at scale 384
- `translation_x_pos`: active discrete centroid `1.288`, smoothed centroid `1.321`, cross-shell drift `0.168`, alignment gap `0.705`, shell entropy `0.704`
- `translation_x_neg`: active discrete centroid `1.290`, smoothed centroid `1.321`, cross-shell drift `0.167`, alignment gap `0.710`, shell entropy `0.707`

Interpretation:
- the envelope layer smooths shell boundaries without destroying the original translation classification at the larger scale
- alignment gap remains non-trivial, so this is not a full fix yet
- but it is now a runnable prototype that preserves the original skeleton while adding a more continuous outer representation

## Design conclusion
Changing the origin or shell slicing changes the upper chain because the Stage-1 stack is built on explicit projection and aggregation. This prototype does **not** discard that stack. Instead it:
1. keeps the original projection skeleton as the source of truth
2. computes a continuous envelope above it
3. exposes drift/alignment metrics instead of silently replacing the original readout

That means the next steps can stay in engineering mode:
- compare origin choices through the same envelope layer
- compare shell slicing through the same envelope layer
- test whether the continuous envelope reduces shell-boundary amplification without erasing the original comparator path
