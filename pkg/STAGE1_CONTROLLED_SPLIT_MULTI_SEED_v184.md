# STAGE1 CONTROLLED SPLIT MULTI-SEED v184

## What this step does

v184 extends v183 from a single-seed controlled floating split to a two-seed panel.
The only question tested here is:

**On the current floating-chain baseline, is downstream hardening driven more directly by preload-like background support, or by vestibular rotation tangential gain?**

## Panel

- baseline: current v176 floating-chain baseline embedded in the continuing workspace
- seeds: 7, 8
- cases:
  - rotation_z_pos
  - rotation_z_neg
- interventions:
  - preload_background_cut
  - vestibular_rotation_tangential_gain_cut
  - combined_background_and_vestibular_cut

## Current result

Across both seeds, the best direct downstream driver is:

**vestibular_rotation_tangential_gain_cut**

Seedwise result:

- seed 7: vestibular_rotation_tangential_gain_cut
- seed 8: vestibular_rotation_tangential_gain_cut

Mean dynamic downstream drops:

- preload_background_cut:
  - readout shell virtualization drop ≈ 0.000315
  - interface protocol transport drop ≈ 0.000503
- vestibular_rotation_tangential_gain_cut:
  - readout shell virtualization drop ≈ 0.023089
  - interface protocol transport drop ≈ 0.047546
- combined_background_and_vestibular_cut:
  - readout shell virtualization drop ≈ 0.022899
  - interface protocol transport drop ≈ 0.044039

## Interpretation

The current floating-chain downstream hardening is not mainly carried by preload-like background support.
The more direct current driver remains the vestibular rotation tangential feed.

This does **not** mean preload/anti-sag is irrelevant.
It means that under the current floating regime, preload behaves more like a background body-state constraint,
while vestibular tangential gain more directly determines whether downstream readout/interface hardening holds.

## Why this matters

This lets the project stop cycling on the broad question:

- “is the project still secretly ground-contact?”

That question is no longer the main bottleneck.
The bottleneck has moved to:

- **what directly stabilizes downstream hardening inside the floating chain?**

v184 is the first multi-seed step that answers this with a current working result.

## Next step

v185 should separate the remaining downstream hardening problem into:

1. rotation-positive vs rotation-negative asymmetry
2. shell virtualization vs protocol transport divergence
3. seed-sensitive weakness under seed 8
