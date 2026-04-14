# STAGE1 NEGATIVE BRANCH BOUNDARY REPAIR v190

## What this round does

This round turns v189's qualitative repair idea into a thresholded boundary-repair experiment.

Target:
- case: `rotation_z_neg`
- intervention: `vestibular_rotation_tangential_gain_cut`
- seeds: `7`, `8`

Sweep:
- readout-side classification-boundary hardening boosts
- `[0.0, 0.005, 0.01, 0.015, 0.02, 0.04, 0.06, 0.08]`

## Core result

- `seed7` original cut label: `translation`
- `seed7` minimal rescue boost: `0.01`
- `seed8` original cut label: `rotation`
- `seed8` does not require rescue

Most important constraint-preserving result:
- rescue happens through classification-boundary strengthening
- `shell_virtualization` stays unchanged during rescue

## Engineering interpretation

The current phase has a finite endpoint.

If the negative branch can be rescued at the readout boundary with a small boost and without increasing shell-level virtualization, then the correct next move is **boundary repair**, not bottom-structure redesign.

## Stage stop rule

Stop digging deeper in this phase if all of the following hold:

1. negative-branch rescue is achievable by readout-side margin hardening
2. rescue does not require shell_virtualization gain
3. direct-driver diagnosis remains on the vestibular tangential branch

If these hold, close the phase and freeze the conclusion as:

`negative-branch failure is currently classification-boundary softness first`
