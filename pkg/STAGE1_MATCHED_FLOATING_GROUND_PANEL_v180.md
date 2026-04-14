# Stage-1 matched floating-vs-ground panel v180

## What this version does
This version executes the explicit next step from v176: run a **matched dynamic stimulus panel** on an earlier full engineering package and compare it directly with the current stage.

The matched panel here uses the same nominal stimulus family and nominal parameters across:

- `step20`
- `step25`
- `stage_v176`

Panel:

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
- `seed=7` for current `stage_v176`

## Main result
The strongest correction from this matched panel is:

**zero-contact floating behavior is already present by `step20` on this panel.**

The coarse contact-level split is therefore **not** best described as:

- `step20 = still ground`
- `step25 = first floating`

Instead, on this matched panel it is more accurate to say:

- `step20` already runs as a floating/no-contact dynamic panel,
- `step25` preserves that no-contact behavior,
- `stage_v176` mainly strengthens downstream readout/interface hardening rather than introducing no-contact behavior from scratch.

## Headline comparison
### Dynamic mean floor-contact ratio
- `step20`: **0.0**
- `step25`: **0.0**
- `stage_v176`: **0.0**

### Dynamic readout expected matches
(counting only the 4 dynamic cases)
- `step20`: **4/4**
- `step25`: **4/4**
- `stage_v176`: **4/4**

### Dynamic interface expected matches
(counting only the 4 dynamic cases)
- `step20`: **3/4**
- `step25`: **3/4**
- `stage_v176`: **4/4**

### Dynamic process matches
- `step20`: **N/A** at this comparison level (process-calculator protocol not evaluated here)
- `step25`: **N/A** at this comparison level
- `stage_v176`: **4/4**

## Per-case reading
### `translation_x_pos`
All three stages are clearly translation on this panel.

### `translation_x_neg`
All three stages are also translation on this panel.

### `rotation_z_pos`
- `step20` and `step25` still show mixed downstream handling.
- `stage_v176` becomes cleaner: readout is fully rotation, interface is rotation-dominant.

### `rotation_z_neg`
This is still the weakest case.
- `step20` and `step25` remain mixed / partially misassigned downstream.
- `stage_v176` improves process-level rotation typing, but readout/interface are still mixed.

## Interpretation
The matched panel suggests that the more useful split is not simply:

- contact vs no-contact

but rather:

- **already-floating but still weakly hardened downstream decoding** (`step20`, `step25`)
- **floating plus stronger downstream hardening** (`stage_v176`)

So the lineage story becomes more precise:

1. the zero-contact floating regime appears no later than `step20` on this matched panel,
2. `step25` preserves and extends that regime,
3. `stage_v176` contributes extra downstream hardening, especially for rotation-side separation.

## What this changes
This reduces the temptation to over-read `step25` as the singular point where floating suddenly appears.

A more careful view is:
- floating/no-contact behavior is already materially present by `step20`,
- later stages mostly strengthen how the chain is read and stabilized downstream.

## Next step
The best next step is not another abstract reinterpretation.
It is:

**matched panel v181 with a broader seed grid and one additional early anchor (`step12` or `step13`) for physical-only comparison**, so we can separate:
- contact disappearance,
- floating support emergence,
- downstream readout/interface hardening.
