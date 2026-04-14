# STAGE2_ORIGIN_FAMILY_PROTOTYPE_v156

## What was built
- integrated `sensor_origin_mode` into Stage-1 sensor extraction
- integrated v154 `projection envelope` and v155 `origin dual-mode comparison` into the complete core workspace
- added `src/cell_sphere_core/stage2/origin_family.py`
- added `scripts/run_origin_family_prototype_v156.py`
- added `tests/test_origin_family_prototype_v156.py`
- added the Stage-1 information loss / rewrite table

## What the prototype does
The prototype upgrades origin from a single point to a lightweight stateful family object with:
- `physical_center`
- `chart_center`
- `information_center`
- `observability_center`
- `spread`
- `confidence`
- `chart_information_gap`
- `physical_information_gap`

It also adds:
- temporal smoothing on the observability center
- soft shell membership around rest shell radii
- dual-origin residual comparison between `inner_anchor_center` and `global_centroid`

## Test/build status
- integrated pytest collection: 17 tests collected
- origin family prototype build: completed for `55/384` cells, `seed 7/8`, `translation_x_pos/x_neg`

## Main finding
For the current symmetric translation regime, the two origin modes remain numerically close at the chart-center level (`mean origin shift norm` stays near 0.000000).
That means the new origin-family layer is not yet exposing a large center relocation under these exact runs.

However, the upper-chain residuals still move:
- `alignment_gap_delta` is consistently negative across all 8 comparisons
- shell centroid / channel summaries still change under origin-mode switching

This means the current v156 prototype is already useful in one concrete way:
**it separates “center drift” from “representation drift”.**
Right now, under these runs, most of the difference sits on the representation side rather than on a large center jump.

## Why this matters
This is a better failure mode than the earlier hard-shell pipeline.
Instead of forcing every origin change to become a discrete shell identity jump, v156 can now say:
- the center family stayed nearly fixed
- but readout / interface statistics still reorganized

That gives a cleaner next-step target:
- search for non-symmetric regimes where the origin family itself separates more strongly
- compare whether `origin_family_gap` predicts shell relocation better than hard chart-origin alone

## Deliverables
- `STAGE1_INFORMATION_LOSS_AND_REWRITE_TABLE_v156.md`
- `outputs/origin_family_prototype_v156/origin_family_prototype_report_v156.json`
- `outputs/origin_family_prototype_v156/origin_family_prototype_summary_v156.json`
