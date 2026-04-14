# Stage-1 hierarchical gate+sign N128 probe

Goal: probe whether the tuned N64/N96 external readout survives a first unseen larger scale (N128, seed 7).

- overall accuracy: 0.571
- key observation: all translation cases remain correct, but baseline and both rotation cases leak into the translation branch.

## By case

- baseline: label=baseline predicted=translation_x_pos stage1=translation dt=39.872 dn=95.440
- rotation_z_pos_early_soft: label=rotation_z_pos predicted=translation_x_neg stage1=translation dt=45.287 dn=80.449
- rotation_z_pos_late_sharp: label=rotation_z_pos predicted=translation_x_neg stage1=translation dt=100.245 dn=116.961
- translation_x_neg_early_soft: label=translation_x_neg predicted=translation_x_neg stage1=translation dt=33.740 dn=79.829
- translation_x_neg_late_sharp: label=translation_x_neg predicted=translation_x_neg stage1=translation dt=32.751 dn=78.151
- translation_x_pos_early_soft: label=translation_x_pos predicted=translation_x_pos stage1=translation dt=32.146 dn=77.542
- translation_x_pos_late_sharp: label=translation_x_pos predicted=translation_x_pos stage1=translation dt=33.005 dn=80.852

## Hard conclusion

- the tuned gate+sign readout solves the N64/N96 stressed panel but does not yet scale cleanly to N128
- the failure mode is no longer sign within translation
- the failure mode is stage-1 scale drift: baseline and rotation become closer to the translation branch under the current normalization and gate geometry
- the next task is scale-adaptive stage-1 gating, not reopening the physical core