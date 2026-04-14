# CURRENT PROJECT STATE AND HANDOFF v186

## Current state
The project remains in the Stage-1 implementation-profile / structured tracing lane.
It is **not** back in abstract shell-level theorizing.

## What v186 established
Under the current best direct-driver cut (`vestibular_rotation_tangential_gain_cut`):
- `rotation_z_pos` has the higher mean combined fragility.
- `rotation_z_pos` is consensus `interface_first`.
- `rotation_z_neg` has the higher mean readout shell-virtualization drop.
- `rotation_z_neg` is seed-sensitive: seed7 looks interface-first, seed8 flips to readout-first.

## Practical interpretation
The downstream hardening problem is no longer a single undifferentiated object.
There are now at least two branch-shaped fragility modes:
- a positive branch that is dominated by interface protocol transport loss,
- a negative branch whose first visible crack can move into readout shell virtualization.

## Next recommended work
v187 should focus on the negative branch seed-sensitive flip:
- compare seed7 vs seed8 specifically on `rotation_z_neg`,
- decompose shell-virtualization loss into channelization vs margin vs shell role drift,
- confirm whether the interface weakness is secondary or genuinely absent in seed8.
