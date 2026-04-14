# CURRENT PROJECT STATE AND HANDOFF v185

## Current state

The project is no longer primarily trying to prove whether the chain is still trapped inside a ground-contact regime. That split has become much more stable:

- `step12` remains the contact-bearing legacy anchor
- `step20 / step25 / stage_v176` remain zero-contact floating anchors

The active next question is narrower:

- which branch of downstream hardening remains most fragile under the current best direct-driver intervention

## Current best direct-driver conclusion

Across two seeds, the best direct driver for downstream hardening remains:

- `vestibular_rotation_tangential_gain_cut`

while `preload_background_cut` stays near-zero at the downstream level and is therefore treated as a background support constraint rather than the main direct driver.

## What v185 adds

v185 decomposes the downstream fragility into:

- `rotation_z_pos` vs `rotation_z_neg`
- `shell_virtualization` vs `protocol_transport`
- `seed7` vs `seed8`

## Immediate next step after v185

Move to a mechanism-side split only after the weaker downstream rotation branch is identified clearly enough. Do not reopen the broader floating-vs-ground question first.
