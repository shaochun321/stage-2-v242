# STAGE1 N160 EARLY-SHARP SIGN AUDIT

## Goal
Audit whether N160 early-sharp translation sign itself is fundamentally unreadable, or whether the richer-nuisance failure is mainly a profile-routing problem.

## Current sign keys
- `layered_coupling_track_source_circ_z`
- `discrete_channel_track_source_dir_x`

## Current-key early-sharp accuracy

- N64: 1.000
- N96: 0.833
- N128: 1.000
- N160: 0.833

## Top early-sharp robust features

- `discrete_channel_track_swirl_circulation_family_shell_0`: score=0.383, consistency=0.50, min_abs=1.562; N64=1.562, N96=-2.209, N128=24.232, N160=22.409
- `discrete_channel_track_swirl_circulation_family_inner_level`: score=0.383, consistency=0.50, min_abs=1.562; N64=1.562, N96=-2.209, N128=24.232, N160=22.409
- `layered_coupling_track_axisbal_x`: score=0.383, consistency=0.50, min_abs=1.674; N64=1.886, N96=-1.674, N128=-4.438, N160=-4.934
- `layered_coupling_track_dir_x`: score=0.353, consistency=0.50, min_abs=1.787; N64=1.914, N96=-1.787, N128=-2.503, N160=-2.346
- `layered_coupling_track_source_dir_x`: score=0.353, consistency=0.50, min_abs=1.787; N64=1.914, N96=-1.787, N128=-2.503, N160=-2.346
- `layered_coupling_track_bandwidth_shell_2`: score=0.309, consistency=1.00, min_abs=0.453; N64=-1.428, N96=-0.825, N128=-0.453, N160=-1.819
- `discrete_channel_track_dissipation_load`: score=0.305, consistency=0.50, min_abs=1.195; N64=-1.195, N96=2.356, N128=2.986, N160=4.227
- `discrete_channel_track_axial_polar_family_shell_0`: score=0.277, consistency=1.00, min_abs=0.554; N64=-1.553, N96=-0.554, N128=-10.532, N160=-22.136
- `discrete_channel_track_axial_polar_family_inner_level`: score=0.277, consistency=1.00, min_abs=0.554; N64=-1.553, N96=-0.554, N128=-10.532, N160=-22.136
- `local_propagation_track_axisbal_x`: score=0.269, consistency=0.50, min_abs=1.230; N64=1.899, N96=-1.230, N128=-4.149, N160=-4.700
- `local_propagation_track_transfer_shell_0`: score=0.230, consistency=1.00, min_abs=0.383; N64=-1.809, N96=-0.383, N128=-0.679, N160=-0.525
- `local_propagation_track_transfer_attenuation_inner_level`: score=0.230, consistency=1.00, min_abs=0.383; N64=-1.809, N96=-0.383, N128=-0.679, N160=-0.525

## Best simple early-sharp subset trials

- keys=['layered_coupling_track_axisbal_x'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.470
- keys=['layered_coupling_track_dir_x'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.470
- keys=['layered_coupling_track_source_dir_x'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.470
- keys=['local_propagation_track_axisbal_x'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.470
- keys=['layered_coupling_track_axisbal_x', 'layered_coupling_track_dir_x'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.440
- keys=['layered_coupling_track_axisbal_x', 'layered_coupling_track_source_dir_x'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.440
- keys=['layered_coupling_track_axisbal_x', 'layered_coupling_track_bandwidth_shell_2'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.440
- keys=['layered_coupling_track_axisbal_x', 'local_propagation_track_axisbal_x'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.440
- keys=['layered_coupling_track_dir_x', 'layered_coupling_track_source_dir_x'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.440
- keys=['layered_coupling_track_dir_x', 'local_propagation_track_axisbal_x'] | N64=1.000, N96=1.000, N128=1.000, N160=1.000, score=1.440

## Hard conclusion

- Early-sharp translation sign is **not** intrinsically unreadable at N160.
- There exist simple 1-feature and 2-feature sign observables that stay clean across 64/96/128/160 on the early-sharp-only panel.
- This shifts the richer-nuisance early-sharp failure away from “missing sign observables” and toward “profile routing / profile conditioning is still too weak”.
- The next high-value move is to improve how the external readout recognizes or conditions on early-sharp translation, not to reopen the physical core.