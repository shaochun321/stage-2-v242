# Stage-1 hierarchical gate+sign tuned audit

Goal: tighten the stage-1 translation-vs-nontranslation gate and retune the sign basis without reopening the physical core.

Normalization reference: N64 minimal panel.
Gate/train reference: N64 stressed panel.
Sign reference: N64 minimal translation panel.

## N64 leave-one-seed-out

- overall accuracy: 1.000
- translation accuracy: 1.000

### By case

- baseline (baseline): 1.000
- rotation_z_pos_early_soft (rotation_z_pos): 1.000
- rotation_z_pos_late_sharp (rotation_z_pos): 1.000
- translation_x_neg_early_soft (translation_x_neg): 1.000
- translation_x_neg_late_sharp (translation_x_neg): 1.000
- translation_x_pos_early_soft (translation_x_pos): 1.000
- translation_x_pos_late_sharp (translation_x_pos): 1.000

## N96 generalization

- overall accuracy: 1.000
- translation accuracy: 1.000

### By case

- baseline (baseline): 1.000
- rotation_z_pos_early_soft (rotation_z_pos): 1.000
- rotation_z_pos_late_sharp (rotation_z_pos): 1.000
- translation_x_neg_early_soft (translation_x_neg): 1.000
- translation_x_neg_late_sharp (translation_x_neg): 1.000
- translation_x_pos_early_soft (translation_x_pos): 1.000
- translation_x_pos_late_sharp (translation_x_pos): 1.000

## Translation gate keys

- discrete_channel_track_bandwidth_attenuation_shell_gradient_std
- discrete_channel_track_bandwidth_attenuation_shell_gradient_mean
- bundle_rotation_signal_mean

## Nontranslation refinement keys

- discrete_channel_track_transfer_std

## Sign keys

- discrete_channel_track_source_circ_z
- local_propagation_track_dynamic_phasic_family_shell_2
- bundle_rotation_signal_mean

## Hard conclusion

- the current late-sharp rotation leak can be removed at the external readout layer
- the remaining weak positive-translation edge can also be absorbed without reopening the physical core
- this makes the external readout, not the physical core, the current primary leverage point