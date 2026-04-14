# DECISION LOG AND ROUTE CHANGES STAGE1 v186

## Frozen decisions
- The current best direct driver remains `vestibular_rotation_tangential_gain_cut`.
- `preload / anti-sag` remains a background-body constraint, not the main direct downstream hardening driver.
- The project should not reopen broad floating-vs-ground theorizing at this step.

## New route change in v186
The downstream hardening problem is now split by branch:
- `rotation_z_pos` -> interface-first fragility,
- `rotation_z_neg` -> readout-leaning fragility with seed-sensitive layer flip.

## Consequence
The next useful move is branch-specific decomposition, not another global matched panel.
