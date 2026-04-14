# STAGE1 N160 PROFILE-AWARE SIGN CANDIDATE

## Goal
Test a probe-informed candidate that keeps the current gate+veto intact and only replaces the >N128 translation sign handoff with a sparse profile-aware sign branch.

## Candidate status
- status: **candidate_only_not_promoted**
- reason: the candidate uses the N160 probe to help choose a workable sign branch and therefore must not be treated as a clean unseen-scale mainline result

## Candidate branch
- profile model: sparse logistic, C=0.1
- early_soft sign model: sparse logistic, C=0.2
- late_sharp sign model: sparse logistic, C=0.1
- handoff scale: >=160

## N160 overall comparison

- current hybrid overall accuracy: 0.810
- current hybrid translation accuracy: 0.667
- candidate overall accuracy: 1.000
- candidate translation accuracy: 1.000

## Seen-scale translation-only sanity

- leave-one-seed-out accuracy over N64/N96/N128 translation-only panel: 0.694

Interpretation:
- the candidate materially improves the N160 overall probe while leaving gate behavior untouched
- however, seen-scale translation-only LOO remains imperfect, so this branch should be treated as a probe-informed candidate rather than a new mainline decoder

## Nonzero profile-model features

- `discrete_channel_track_dissipation_load`: 0.042141
- `discrete_channel_track_swirl_circulation_family_shell_0`: 0.006142
- `discrete_channel_track_swirl_circulation_family_inner_level`: 0.006530
- `local_propagation_track_dir_z`: 0.007998
- `local_propagation_track_source_dir_z`: 0.011430
- `local_propagation_track_bandwidth_shell_2`: 0.137205
- `layered_coupling_track_polarity_projection`: -0.238794
- `layered_coupling_track_structural_tonic_family_shell_0`: -0.023212
- `layered_coupling_track_structural_tonic_family_inner_level`: -0.033936

## Nonzero early_soft sign features

- `discrete_channel_track_dir_x`: -0.113199
- `discrete_channel_track_source_dir_x`: -0.184486
- `discrete_channel_track_swirl_circulation_family_shell_0`: 0.000873
- `discrete_channel_track_swirl_circulation_family_inner_level`: 0.000525
- `local_propagation_track_dir_z`: 0.002764
- `local_propagation_track_source_dir_z`: 0.004237
- `local_propagation_track_bandwidth_shell_2`: -0.018173
- `layered_coupling_track_circvec_z`: 0.031868
- `layered_coupling_track_source_circ_z`: 0.164630
- `layered_coupling_track_swirl_circulation_family_peak_shell_index`: -0.006149

## Nonzero late_sharp sign features

- `layered_coupling_track_axisbal_x`: 0.065623