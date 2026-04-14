# Stage-1 Intervention Decomposition v172

This step splits the mixed v171 tangential cut into cleaner intervention groups and compares which factor most directly suppresses reader/interface outputs.

## Ranked interventions by reader/interface suppression
- pure_tangential_support_cut: tangential_motion Δ=0.010109, mode_contrast Δ=-0.014357, shell_virtualization Δ=0.002689, protocol_transport Δ=0.000782
- pure_outer_shear_cut: tangential_motion Δ=0.000109, mode_contrast Δ=-0.003823, shell_virtualization Δ=0.000277, protocol_transport Δ=0.000832
- pure_tangential_damping_cut: tangential_motion Δ=-0.000535, mode_contrast Δ=-0.001293, shell_virtualization Δ=0.000114, protocol_transport Δ=-0.000095

- best current shell/interface suppression: pure_tangential_support_cut

## Interpretation
The current dynamic reader/interface path is more directly weakened by **tangential support reduction** than by pure tangential damping. Pure damping alone does not reliably reduce tangential motion in the desired direction, while pure outer shear reduction weakly affects shell/interface outputs but not as strongly as tangential support reduction.

This is still simulator-level small intervention tracing, but now with cleaner factor separation than v171.
