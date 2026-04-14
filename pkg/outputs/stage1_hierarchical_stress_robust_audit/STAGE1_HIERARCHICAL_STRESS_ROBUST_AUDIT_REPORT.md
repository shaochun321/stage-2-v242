# Stage-1 hierarchical stress robust audit

Goal: apply a nuisance-robust hierarchical decoder candidate using sign-stable z-circulation features while keeping the external readout simple.

## N64

- overall accuracy: 0.952
- translation accuracy: 0.917

### By case

- baseline (baseline): 1.000
- rotation_z_pos_early_soft (rotation_z_pos): 1.000
- rotation_z_pos_late_sharp (rotation_z_pos): 1.000
- translation_x_neg_early_soft (translation_x_neg): 1.000
- translation_x_neg_late_sharp (translation_x_neg): 1.000
- translation_x_pos_early_soft (translation_x_pos): 0.667
- translation_x_pos_late_sharp (translation_x_pos): 1.000

## N96

- overall accuracy: 0.857
- translation accuracy: 0.917

### By case

- baseline (baseline): 1.000
- rotation_z_pos_early_soft (rotation_z_pos): 1.000
- rotation_z_pos_late_sharp (rotation_z_pos): 0.333
- translation_x_neg_early_soft (translation_x_neg): 1.000
- translation_x_neg_late_sharp (translation_x_neg): 1.000
- translation_x_pos_early_soft (translation_x_pos): 1.000
- translation_x_pos_late_sharp (translation_x_pos): 0.667

## Key sets

### Translation-group keys
- discrete_channel_track_swirl_circulation_family_shell_0
- discrete_channel_track_swirl_circulation_family_inner_level
- layered_coupling_track_bandwidth_shell_2
- discrete_channel_track_bandwidth_shell_2

### Nontranslation keys
- discrete_channel_track_transfer_std

### Sign keys
- layered_coupling_track_circvec_z
- layered_coupling_track_source_circ_z
- local_propagation_track_circvec_z
- local_propagation_track_source_circ_z
- discrete_channel_track_circvec_z
- discrete_channel_track_source_circ_z
- bundle_fast_event_mean
- discrete_channel_track_dynamic_phasic_family_shell_2