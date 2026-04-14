# CURRENT PROJECT STATE AND HANDOFF v187

## Current state
The project remains in the Stage-1 implementation-profile / structured tracing lane.
It is not back in uncontrolled shell-level theorizing.

## What v187 established
Under the current best direct-driver cut (`vestibular_rotation_tangential_gain_cut`):
- `rotation_z_neg` is now explicitly confirmed as a **seed-sensitive downstream failure-layer flip**.
- `seed7` remains `interface_first`.
- `seed8` flips to `readout_first`.
- the dominant readout-side subcomponent is `classification_margin`.

## Practical interpretation
This does **not** yet force a bottom-structure rewrite.
The first actionable instability is downstream, especially on the negative-branch readout side.

## Next recommended work
v188 should split negative-branch readout hardening into:
- channelization,
- classification margin,
- shell virtualization / role handling.
