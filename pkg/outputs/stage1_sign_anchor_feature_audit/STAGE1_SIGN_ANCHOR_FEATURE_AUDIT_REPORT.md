# Stage-1 sign-anchor feature audit

Goal: rebuild the external readout on a feature subset that preserves translation sign across 64/96 cells.

## Best subset

- k: 48
- within N64 accuracy: 1.000
- within N96 accuracy: 1.000
- cross-scale accuracy: 0.917
- translation projection accuracy: 0.833
- translation mean margin: 1.762

Selected features:
- layered_coupling_track_circvec_z
- layered_coupling_track_source_circ_z
- local_propagation_track_circvec_z
- local_propagation_track_source_circ_z
- discrete_channel_track_circvec_z
- discrete_channel_track_source_circ_z
- bundle_fast_event_mean
- discrete_channel_track_dynamic_phasic_family_shell_2
- layered_coupling_track_event_flux
- local_propagation_track_event_flux
- local_propagation_track_dynamic_phasic_family_shell_2
- layered_coupling_track_bandwidth_shell_1
- discrete_channel_track_event_flux
- agg_event
- discrete_channel_track_circulation_projection
- discrete_channel_track_signed_circulation
- local_propagation_track_bandwidth_shell_1
- local_propagation_track_circulation_projection
- local_propagation_track_signed_circulation
- layered_coupling_track_dynamic_phasic_family_shell_2
- bundle_burst_signal_mean
- discrete_channel_track_dynamic_phasic_family_shell_3
- discrete_channel_track_dynamic_phasic_family_outer_level
- discrete_channel_track_dynamic_phasic_family_shell_gradient_mean
- layered_coupling_track_circulation_projection
- layered_coupling_track_signed_circulation
- local_propagation_track_dynamic_phasic_family_shell_3
- local_propagation_track_dynamic_phasic_family_outer_level
- layered_coupling_track_dynamic_phasic_family_shell_3
- layered_coupling_track_dynamic_phasic_family_outer_level
- bundle_slow_tonic_mean
- agg_static
- local_propagation_track_dynamic_phasic_family_shell_gradient_mean
- discrete_channel_track_bandwidth_shell_1
- discrete_channel_track_vibration_drive
- layered_coupling_track_dynamic_phasic_family_shell_gradient_mean
- agg_magnitude
- local_propagation_track_vibration_drive
- discrete_channel_track_transfer_shell_2
- discrete_channel_track_structural_tonic_family_shell_0
- discrete_channel_track_structural_tonic_family_inner_level
- bundle_electrical_potential_mean
- agg_polarity_abs
- bundle_medium_drive_mean
- layered_coupling_track_structural_tonic_family_centroid_shell_index
- local_propagation_track_structural_tonic_family_centroid_shell_index
- local_propagation_track_transfer_shell_2
- layered_coupling_track_vibration_drive

## Top sign-stable features

- layered_coupling_track_circvec_z: delta64=1.513, delta96=2.005, same_sign=True, score=1.340
- layered_coupling_track_source_circ_z: delta64=1.513, delta96=2.005, same_sign=True, score=1.340
- local_propagation_track_circvec_z: delta64=1.479, delta96=2.193, same_sign=True, score=1.229
- local_propagation_track_source_circ_z: delta64=1.479, delta96=2.193, same_sign=True, score=1.229
- discrete_channel_track_circvec_z: delta64=1.450, delta96=2.311, same_sign=True, score=1.149
- discrete_channel_track_source_circ_z: delta64=1.450, delta96=2.311, same_sign=True, score=1.149
- bundle_fast_event_mean: delta64=-0.783, delta96=-0.553, same_sign=True, score=0.473
- discrete_channel_track_dynamic_phasic_family_shell_2: delta64=-0.377, delta96=-0.369, same_sign=True, score=0.366
- layered_coupling_track_event_flux: delta64=-0.933, delta96=-0.491, same_sign=True, score=0.336
- local_propagation_track_event_flux: delta64=-0.889, delta96=-0.472, same_sign=True, score=0.326
- local_propagation_track_dynamic_phasic_family_shell_2: delta64=-0.398, delta96=-0.337, same_sign=True, score=0.315
- layered_coupling_track_bandwidth_shell_1: delta64=-0.314, delta96=-0.318, same_sign=True, score=0.313
- discrete_channel_track_event_flux: delta64=-0.845, delta96=-0.449, same_sign=True, score=0.310
- agg_event: delta64=-0.353, delta96=-0.476, same_sign=True, score=0.310
- discrete_channel_track_circulation_projection: delta64=-0.310, delta96=-0.319, same_sign=True, score=0.307
- discrete_channel_track_signed_circulation: delta64=-0.310, delta96=-0.319, same_sign=True, score=0.307
- local_propagation_track_bandwidth_shell_1: delta64=-0.651, delta96=-0.395, same_sign=True, score=0.305
- local_propagation_track_circulation_projection: delta64=-0.285, delta96=-0.306, same_sign=True, score=0.277
- local_propagation_track_signed_circulation: delta64=-0.285, delta96=-0.306, same_sign=True, score=0.277
- layered_coupling_track_dynamic_phasic_family_shell_2: delta64=-0.427, delta96=-0.302, same_sign=True, score=0.258