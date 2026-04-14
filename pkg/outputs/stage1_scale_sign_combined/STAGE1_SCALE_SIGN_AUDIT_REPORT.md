# Stage-1 scale/sign audit report

## Decision

The 64-cell panel remains the stable primary reference. The audit now tests whether the same response families survive at 96 cells without collapsing sign structure under translation.

## Within-scale classification

- N64 leave-one-seed-out accuracy: 1.000
- N96 leave-one-seed-out accuracy: 0.833

Interpretation: if N96 stays classifiable within its own scale but mis-projects against N64, the problem is scale transfer and sign anchoring, not total signal collapse.

## N96 projected against N64 centroids

- seed 7 baseline: projected to baseline (margin to second: 7.497)
- seed 7 rotation_z_pos: projected to rotation_z_pos (margin to second: 14.176)
- seed 7 translation_x_neg: projected to translation_x_neg (margin to second: 0.809)
- seed 7 translation_x_pos: projected to translation_x_neg (margin to second: 2.368)
- seed 8 baseline: projected to baseline (margin to second: 7.612)
- seed 8 rotation_z_pos: projected to rotation_z_pos (margin to second: 15.869)
- seed 8 translation_x_neg: projected to translation_x_pos (margin to second: 4.884)
- seed 8 translation_x_pos: projected to translation_x_pos (margin to second: 3.800)
- seed 9 baseline: projected to baseline (margin to second: 7.869)
- seed 9 rotation_z_pos: projected to rotation_z_pos (margin to second: 14.568)
- seed 9 translation_x_neg: projected to translation_x_neg (margin to second: 0.899)
- seed 9 translation_x_pos: projected to translation_x_pos (margin to second: 2.153)

## Translation x_pos drift

- N96 translation_x_pos centroid distance to N64 translation_x_pos: 11.945
- N96 translation_x_pos centroid distance to N64 translation_x_neg: 13.258
- N96 translation_x_pos centroid distance to N64 translation_x_pos: 11.945

Top drifting features for translation_x_pos:
- layered_coupling_track_dir_z: delta 3.070
- layered_coupling_track_source_dir_z: delta 3.070
- local_propagation_track_dir_z: delta 2.900
- local_propagation_track_source_dir_z: delta 2.900
- discrete_channel_track_dir_z: delta 2.825
- discrete_channel_track_source_dir_z: delta 2.825
- discrete_channel_track_circvec_y: delta 1.885
- discrete_channel_track_source_circ_y: delta 1.885
- layered_coupling_track_dynamic_phasic_family_peak_shell_index: delta -1.794
- local_propagation_track_circvec_y: delta 1.765
- local_propagation_track_source_circ_y: delta 1.765
- local_propagation_track_bandwidth_shell_2: delta -1.653

## Hard conclusion

If N96 remains separable within-scale yet translation_x_pos drifts toward the N64 translation_x_neg reference, then the next refactor target is scale-dependent sign anchoring. The project should not reopen old downstream signed-readout patches. It should instead isolate which interface/track features invert or drift under scale change and tighten anchoring there.