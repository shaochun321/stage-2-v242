# STAGE1 N160 SIGN DRIFT AUDIT

## Goal
Audit why the current v6 scale-adaptive sign handoff fails on **N160 late-sharp translation sign** even though gate stability is preserved.

## Current v6 sign keys
- `layered_coupling_track_source_circ_z`
- `discrete_channel_track_source_dir_x`

## Current-key delta trajectories (pos minus neg)

### layered_coupling_track_source_circ_z

- early_soft: N64=1.800, N96=2.815, N128=1.075, N160=-0.536
- late_sharp: N64=1.915, N96=1.367, N128=2.330, N160=-0.842

### discrete_channel_track_source_dir_x

- early_soft: N64=1.938, N96=-5.543, N128=-8.558, N160=-9.609
- late_sharp: N64=-1.078, N96=-3.036, N128=-2.387, N160=0.757

## Current-key late-sharp sign-only accuracy

- N64: 1.000
- N96: 1.000
- N128: 1.000
- N160: 0.167

Interpretation:
- the current two-key sign handoff is clean on 64/96/128 for late_sharp only, but collapses at N160
- the failure is consistent with a scale-driven sign drift, not with gate collapse

## Top late-sharp robust features

- `discrete_channel_track_dir_z`: score=0.608, consistency=1.00, min_abs=0.878; N64=0.878, N96=1.551, N128=1.036, N160=2.589
- `discrete_channel_track_source_dir_z`: score=0.608, consistency=1.00, min_abs=0.878; N64=0.878, N96=1.551, N128=1.036, N160=2.589
- `discrete_channel_track_axial_polar_family_centroid_shell_index`: score=0.589, consistency=1.00, min_abs=0.766; N64=-1.773, N96=-0.766, N128=-1.096, N160=-1.223
- `local_propagation_track_axial_polar_family_centroid_shell_index`: score=0.423, consistency=1.00, min_abs=0.540; N64=-1.144, N96=-0.540, N128=-0.756, N160=-1.079
- `local_propagation_track_dir_z`: score=0.406, consistency=1.00, min_abs=0.582; N64=0.582, N96=1.095, N128=2.004, N160=2.036
- `local_propagation_track_source_dir_z`: score=0.406, consistency=1.00, min_abs=0.582; N64=0.582, N96=1.095, N128=2.004, N160=2.036
- `layered_coupling_track_polarity_projection`: score=0.340, consistency=1.00, min_abs=0.577; N64=1.241, N96=1.357, N128=0.577, N160=3.754
- `discrete_channel_track_swirl_circulation_family_centroid_shell_index`: score=0.270, consistency=1.00, min_abs=0.328; N64=-0.579, N96=-0.328, N128=-0.434, N160=-0.575
- `discrete_channel_track_coherence`: score=0.260, consistency=1.00, min_abs=0.404; N64=0.480, N96=1.486, N128=0.725, N160=0.404
- `discrete_channel_track_dir_y`: score=0.255, consistency=1.00, min_abs=0.393; N64=0.820, N96=1.597, N128=0.580, N160=0.393
- `discrete_channel_track_source_dir_y`: score=0.255, consistency=1.00, min_abs=0.393; N64=0.820, N96=1.597, N128=0.580, N160=0.393
- `layered_coupling_track_dir_z`: score=0.245, consistency=1.00, min_abs=0.344; N64=0.450, N96=0.344, N128=0.726, N160=1.000

## Best simple late-sharp subset trials

- keys=['discrete_channel_track_axial_polar_family_centroid_shell_index', 'layered_coupling_track_polarity_projection', 'discrete_channel_track_dir_y'] | N64=0.667, N96=0.667, N128=0.500, N160=0.833, score=1.049
- keys=['discrete_channel_track_axial_polar_family_centroid_shell_index', 'layered_coupling_track_polarity_projection', 'discrete_channel_track_source_dir_y'] | N64=0.667, N96=0.667, N128=0.500, N160=0.833, score=1.049
- keys=['discrete_channel_track_dir_y'] | N64=0.667, N96=0.667, N128=0.500, N160=0.667, score=0.942
- keys=['discrete_channel_track_source_dir_y'] | N64=0.667, N96=0.667, N128=0.500, N160=0.667, score=0.942
- keys=['local_propagation_track_axial_polar_family_centroid_shell_index', 'layered_coupling_track_polarity_projection'] | N64=0.833, N96=0.667, N128=0.500, N160=0.667, score=0.940
- keys=['layered_coupling_track_polarity_projection', 'discrete_channel_track_dir_y'] | N64=0.667, N96=0.667, N128=0.667, N160=0.667, score=0.940
- keys=['layered_coupling_track_polarity_projection', 'discrete_channel_track_source_dir_y'] | N64=0.667, N96=0.667, N128=0.667, N160=0.667, score=0.940
- keys=['discrete_channel_track_dir_y', 'discrete_channel_track_source_dir_y'] | N64=0.667, N96=0.667, N128=0.500, N160=0.667, score=0.912
- keys=['discrete_channel_track_axial_polar_family_centroid_shell_index', 'discrete_channel_track_dir_y'] | N64=0.667, N96=0.500, N128=0.500, N160=0.667, score=0.884
- keys=['discrete_channel_track_axial_polar_family_centroid_shell_index', 'discrete_channel_track_source_dir_y'] | N64=0.667, N96=0.500, N128=0.500, N160=0.667, score=0.884

## Hard conclusion

- N160 late-sharp translation sign is now the true front-line drift problem.
- The current v6 sign keys do not extrapolate cleanly to N160 late_sharp.
- There is **no clean drop-in late-sharp replacement** among simple 1-3 feature subsets that also preserves 64/96/128 back-compatibility.
- This points away from reopening the physical core and toward richer translation-sign observables or a more explicit profile-aware readout branch.