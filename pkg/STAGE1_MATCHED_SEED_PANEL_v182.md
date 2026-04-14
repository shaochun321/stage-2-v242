# STAGE1_MATCHED_SEED_PANEL_v182

## What this run does

v182 extends the v180 matched floating-vs-ground panel by adding a second seed and an explicit early legacy anchor.

Anchors:
- early contact-bearing anchor: `step12`
- floating matched anchors: `step20`, `step25`, `stage_v176`

Seeds:
- `seed_7` reuses the validated v180 panel and v181 step12 anchor
- `seed_8` is rerun for `step20`, `step25`, `stage_v176`, plus a fresh `step12` anchor probe

## Matched panel

Stimuli:
- `floating_static`
- `translation_x_pos`
- `translation_x_neg`
- `rotation_z_pos`
- `rotation_z_neg`

Nominal parameters:
- `N=55`
- `t_end=0.2`
- `dt=0.002`
- `translation_accel=85`
- `rotation_alpha=400`
- `onset_fraction=0.24`
- `duration_fraction=0.42`

Step12 anchor probe:
- `N=80`
- `t_end=0.05`
- `dt=0.001`
- `max_steps=50`

## Key result

Across both available seeds:
- `step12` remains contact-bearing
- `step20`, `step25`, and `stage_v176` are all zero-contact on the matched dynamic panel

This means the main lineage split is now stable:

`contact-bearing legacy -> zero-contact floating lineage`

What is **not** equally stable across seeds is downstream hardening.

For `seed_7`:
- `stage_v176` is stronger than `step20/25` on downstream typing, especially interface matching

For `seed_8`:
- zero-contact still holds
- but `stage_v176` no longer cleanly dominates `step20/25` on readout/interface matching

So v182 sharpens the project conclusion:

1. `contact disappearance` is already stable by `step20`
2. `floating emergence` is not the same thing as `downstream hardening`
3. `stage_v176` is best read as a **floating hardened stage with seed-sensitive downstream typing**, not as the first floating stage

## Practical implication

The next experiment should not re-ask whether current stages are still secretly grounded.
That part is now well supported.

The next experiment should ask:
- what specific downstream mechanisms make `stage_v176` harder than `step20/25` in some seeds
- why that hardening is weaker or more fragile in `seed_8`
- whether the relevant split is preload/background vs direct tangential feed
