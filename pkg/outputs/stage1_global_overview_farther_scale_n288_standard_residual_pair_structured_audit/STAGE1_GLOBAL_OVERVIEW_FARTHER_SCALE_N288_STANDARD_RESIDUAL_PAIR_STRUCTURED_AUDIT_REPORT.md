# N288 standard residual pair structured audit

This audit examines the two residual target errors that first appear at the farther unseen scale `N288` under the fixed full-stack readout.

## Pair summary
- target scale: `288`
- target seeds: `[7, 8]`
- seen overall: `1.000`
- target overall: `0.900`
- target translation: `0.917`
- support activations: negative fallback `0`, positive trace bridge `0`

## Residual 1 — `translation_x_neg_early_sharp` -> `rotation_z_pos`
### Structured diagnosis
`separator_overreach_into_true_translation`

### Why
- pre-veto prediction is already `translation_x_neg`
- negative sign remains strongly favored
- failure happens only because the fixed bidirectional curl separator triggers at `N288`
- N256 and seen references for the same case family stay well below the separator threshold

### Key values at failure
- translation distance: `64.972864`
- nontranslation distance: `71.863430`
- gate margin (translation - nontranslation): `-6.890566`
- sign distance pos: `64.202681`
- sign distance neg: `29.021765`
- curl separator feature: `3.057900`
- separator threshold: `2.805122`

## Residual 2 — `baseline` -> `translation_x_pos`
### Structured diagnosis
`baseline_edge_leak_into_translation`

### Why
- curl is low, so this is not a separator event
- the stage-1 crossing is very small (`-0.174754`)
- compared with N256 baseline references, this case has a much tighter gate margin and falls just onto the translation side
- once there, sign readout prefers the positive branch

### Key values at failure
- translation distance: `4.767862`
- nontranslation distance: `4.942616`
- gate margin (translation - nontranslation): `-0.174754`
- sign distance pos: `1.151055`
- sign distance neg: `2.459422`
- curl separator feature: `1.128491`

## Route interpretation
These two residuals do **not** support a route change yet.
They are structured and heterogeneous:
1. one is a true-translation case being overruled by the farther-scale separator
2. one is a narrow baseline-edge leak into the translation branch

The next clean move is a pair-specific controlled audit before escalating to `N288` harder nuisance.
