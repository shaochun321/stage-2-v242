# STAGE1 TRANSLATION RICHER PROFILE SCALE AUDIT

## Goal
Audit whether explicit profile routing and profile-specific sign observables can be learned on seen scales (64/96/128) and extrapolated to N160.

## Top profile-routing features (early_sharp vs non-early)

- `local_propagation_track_dissipation_load`: score=1.850, consistency=1.00, min_abs=2.026; N64=2.026, N96=2.280, N128=2.603, N160=2.507
- `layered_coupling_track_dissipation_load`: score=1.655, consistency=1.00, min_abs=1.936; N64=1.936, N96=2.078, N128=2.874, N160=2.749
- `local_propagation_track_structural_tonic_family_shell_0`: score=1.603, consistency=1.00, min_abs=1.950; N64=1.950, N96=1.950, N128=2.873, N160=3.140
- `local_propagation_track_structural_tonic_family_inner_level`: score=1.603, consistency=1.00, min_abs=1.950; N64=1.950, N96=1.950, N128=2.873, N160=3.140
- `layered_coupling_track_transfer_shell_3`: score=1.540, consistency=1.00, min_abs=1.723; N64=1.723, N96=2.236, N128=2.406, N160=2.225
- `layered_coupling_track_transfer_attenuation_outer_level`: score=1.540, consistency=1.00, min_abs=1.723; N64=1.723, N96=2.236, N128=2.406, N160=2.225
- `layered_coupling_track_swirl_circulation_family_centroid_shell_index`: score=1.525, consistency=1.00, min_abs=1.771; N64=1.771, N96=1.861, N128=2.636, N160=2.249
- `discrete_channel_track_bandwidth_shell_2`: score=1.474, consistency=1.00, min_abs=1.649; N64=2.003, N96=2.316, N128=1.649, N160=2.049
- `discrete_channel_track_dissipation_load`: score=1.463, consistency=1.00, min_abs=1.618; N64=1.618, N96=2.076, N128=2.163, N160=2.006
- `discrete_channel_track_bandwidth_shell_3`: score=1.431, consistency=1.00, min_abs=1.583; N64=2.041, N96=2.102, N128=1.583, N160=2.023

## Best profile-routing subset trials

- keys=['local_propagation_track_dissipation_load', 'discrete_channel_track_bandwidth_shell_3'] | N64=1.000, N96=1.000, N128=0.889, N160=1.000, score=1.421
- keys=['local_propagation_track_dissipation_load', 'discrete_channel_track_bandwidth_attenuation_outer_level'] | N64=1.000, N96=1.000, N128=0.889, N160=1.000, score=1.421
- keys=['layered_coupling_track_transfer_shell_3', 'discrete_channel_track_bandwidth_shell_3', 'discrete_channel_track_bandwidth_attenuation_outer_level'] | N64=1.000, N96=1.000, N128=0.889, N160=1.000, score=1.391
- keys=['layered_coupling_track_transfer_attenuation_outer_level', 'discrete_channel_track_bandwidth_shell_3', 'discrete_channel_track_bandwidth_attenuation_outer_level'] | N64=1.000, N96=1.000, N128=0.889, N160=1.000, score=1.391
- keys=['discrete_channel_track_bandwidth_shell_3', 'discrete_channel_track_bandwidth_attenuation_outer_level', 'layered_coupling_track_structural_tonic_family_shell_3'] | N64=1.000, N96=1.000, N128=0.889, N160=1.000, score=1.391
- keys=['layered_coupling_track_dissipation_load', 'discrete_channel_track_bandwidth_shell_3', 'discrete_channel_track_bandwidth_attenuation_outer_level'] | N64=1.000, N96=1.000, N128=0.833, N160=1.000, score=1.382
- keys=['layered_coupling_track_transfer_shell_3', 'discrete_channel_track_bandwidth_shell_3'] | N64=1.000, N96=1.000, N128=0.889, N160=0.944, score=1.366
- keys=['layered_coupling_track_transfer_shell_3', 'discrete_channel_track_bandwidth_attenuation_outer_level'] | N64=1.000, N96=1.000, N128=0.889, N160=0.944, score=1.366
- keys=['layered_coupling_track_transfer_attenuation_outer_level', 'discrete_channel_track_bandwidth_shell_3'] | N64=1.000, N96=1.000, N128=0.889, N160=0.944, score=1.366
- keys=['layered_coupling_track_transfer_attenuation_outer_level', 'discrete_channel_track_bandwidth_attenuation_outer_level'] | N64=1.000, N96=1.000, N128=0.889, N160=0.944, score=1.366

## Best early_sharp sign subset trials

- keys=['layered_coupling_track_axisbal_x'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.470
- keys=['layered_coupling_track_dir_x'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.470
- keys=['layered_coupling_track_source_dir_x'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.470
- keys=['local_propagation_track_axisbal_x'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.470
- keys=['local_propagation_track_dir_x'] | N64=1.000, N96=0.833, N128=1.000, N160=1.000, score=1.442

## Best non-early sign subset trials

- keys=['discrete_channel_track_bandwidth_shell_2', 'layered_coupling_track_event_flux'] | N64=0.667, N96=0.583, N128=0.583, N160=0.750, score=0.996
- keys=['discrete_channel_track_bandwidth_shell_2', 'local_propagation_track_event_flux'] | N64=0.667, N96=0.583, N128=0.583, N160=0.750, score=0.996
- keys=['discrete_channel_track_dynamic_phasic_family_shell_2', 'local_propagation_track_dynamic_phasic_family_shell_2', 'discrete_channel_track_bandwidth_shell_2'] | N64=0.750, N96=0.500, N128=0.667, N160=0.750, score=0.979
- keys=['discrete_channel_track_bandwidth_shell_2', 'agg_rotation', 'layered_coupling_track_polarity_projection'] | N64=0.750, N96=0.583, N128=0.583, N160=0.750, score=0.979
- keys=['discrete_channel_track_bandwidth_shell_2'] | N64=0.750, N96=0.583, N128=0.667, N160=0.667, score=0.970

## Hard conclusion

- Explicit profile routing is now testable on a clean translation-only richer-profile panel.
- If a small early_sharp-routing key set extrapolates to N160, then the remaining richer-nuisance failure should be attacked as a routing/conditioning problem, not as missing sign observability.
- The next high-value move is to splice the best early_sharp routing subset into the full N160 richer-nuisance decoder and compare against the current hybrid and the earlier probe-informed candidate.