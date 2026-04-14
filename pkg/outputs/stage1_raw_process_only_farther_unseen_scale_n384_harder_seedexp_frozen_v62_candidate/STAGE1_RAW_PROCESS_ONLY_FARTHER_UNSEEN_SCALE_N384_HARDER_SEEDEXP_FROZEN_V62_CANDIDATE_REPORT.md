# Stage-1 raw/process-only farther unseen-scale N384 harder seed-expansion under frozen v62 candidate

This protocol pressure-tests the frozen v62 raw/process-only `Phi_main` outside the frozen `N288 harder` benchmark. No keys, thresholds, centers, or support layers were reselected on target data. The v62 candidate is carried forward exactly as frozen and applied to a fresh `N384` harder panel.

## Frozen carried-forward candidate
- gate keys: `process_state_diagnostics.active_summary.mean_static_index`, `interface_lineage_diagnostics.tracks.local_propagation_track.active_mean_signed_polarity`
- nontranslation key: `state_memory_diagnostics.peak_memory_trace_strength`
- sign key: `interface_lineage_diagnostics.tracks.discrete_channel_track.active_family_axis_balance.dynamic_phasic_family.x`

## Fresh farther unseen target panel
- scale: `N384`
- seeds: `[7, 8, 9, 10, 11, 12, 13, 14]`
- profiles: `early_soft / mid_sharp / late_balanced`
- case count: `80`

## Outcome
- target overall: `1.000`
- target translation: `1.000`
- target errors: `0`
- worst gate support: `4.446769`

## Accuracy by label
- baseline: accuracy `1.000` over `8` cases; min gate support `5.349350`
- rotation_z_pos: accuracy `1.000` over `24` cases; min gate support `4.446769`
- translation_x_neg: accuracy `1.000` over `24` cases; min gate support `6.862899`
- translation_x_pos: accuracy `1.000` over `24` cases; min gate support `6.824559`

## Accuracy by profile
- baseline: accuracy `1.000` over `8` cases; min gate support `5.349350`
- early_soft: accuracy `1.000` over `24` cases; min gate support `6.963599`
- late_balanced: accuracy `1.000` over `24` cases; min gate support `4.953201`
- mid_sharp: accuracy `1.000` over `24` cases; min gate support `4.446769`

## Tightest clean cases by gate support
- seed 14 `rotation_z_pos_mid_sharp`: label `rotation_z_pos`, prediction `rotation_z_pos`, gate support `4.446769`
- seed 10 `rotation_z_pos_mid_sharp`: label `rotation_z_pos`, prediction `rotation_z_pos`, gate support `4.575962`
- seed 9 `rotation_z_pos_mid_sharp`: label `rotation_z_pos`, prediction `rotation_z_pos`, gate support `4.821099`
- seed 11 `rotation_z_pos_mid_sharp`: label `rotation_z_pos`, prediction `rotation_z_pos`, gate support `4.912819`
- seed 10 `rotation_z_pos_late_balanced`: label `rotation_z_pos`, prediction `rotation_z_pos`, gate support `4.953201`
- seed 13 `rotation_z_pos_late_balanced`: label `rotation_z_pos`, prediction `rotation_z_pos`, gate support `5.183211`
- seed 13 `rotation_z_pos_mid_sharp`: label `rotation_z_pos`, prediction `rotation_z_pos`, gate support `5.239991`
- seed 7 `baseline`: label `baseline`, prediction `baseline`, gate support `5.349350`

## Interpretation
- the frozen v62 process-only candidate remains clean on a fresh farther unseen scale that is substantially beyond the frozen N288 benchmark
- this strengthens the reading that the current Stage-1 substrate still carries semantically recoverable structure in provenance-clean coordinates; immediate bottom-layer rewrite remains unjustified
- the stress result also weakens the claim that interface-bundle/global-overview success was only a benchmark artifact at N288

## Honest boundary
- this is still a bounded panel result, not unrestricted all-scale closure
- the panel extends scale and seed coverage, but it still uses the same harder case family (`baseline`, x-translation ±, z-rotation + with `early_soft / mid_sharp / late_balanced`)
- the next honest move is either another farther scale or a broader nuisance family that changes the case grammar, not merely more seed replay of the same exact family
