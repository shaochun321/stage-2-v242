# STAGE1 DOWNSTREAM HARDENING DECOMPOSITION v185

## What this step does

v185 does not reopen the broad `ground vs floating` question. That split is already stable enough under v181-v184. Instead, v185 asks a narrower question:

> Under the current best direct-driver cut (`vestibular_rotation_tangential_gain_cut`), where does downstream hardening remain most fragile?

The decomposition axis is:

- `rotation_z_pos` vs `rotation_z_neg`
- `shell_virtualization` vs `protocol_transport`
- `seed7` vs `seed8`

## Input

v185 reads the v184 multiseed controlled split report and re-expresses it as a downstream fragility map.

## Output

- per-seed downstream fragility rows
- case-mean fragility table
- dominant fragility case under the current best direct-driver intervention

## Current headline

The current best direct-driver remains `vestibular_rotation_tangential_gain_cut`. Under this cut, downstream fragility is not uniform across the rotation cases. The decomposition shows which rotation side carries the larger combined drop once readout shell virtualization and interface protocol transport are inspected together.

## Interpretation rule

This step is still Stage-1 mainline implementation profiling. It is not a new ontology layer and not an audit expansion. It narrows the current question from:

- "is the system floating or not?"

to:

- "given the floating chain, which downstream rotation branch is still the weaker one under the direct driver cut?"
