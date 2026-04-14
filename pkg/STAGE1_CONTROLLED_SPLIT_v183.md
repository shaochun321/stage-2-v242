# Stage-1 Controlled Split v183

This step moves directly into the next bounded experiment instead of opening a new theory branch. It performs a small current-floating-regime split on the rotation panel to separate:

- preload / anti-sag like background support, and
- vestibular_rotation_tangential_gain as a direct downstream feed.

## Panel
- cases: rotation_z_pos, rotation_z_neg
- seed: 7
- num_cells: 55
- t_end/dt: 0.2 / 0.002

## Ranked interventions by downstream suppression
- vestibular_rotation_tangential_gain_cut: tangential_motion Δ=0.34334, mode_contrast Δ=-0.229411, shell_virtualization Δ=0.023297, protocol_transport Δ=0.087136, readout_nonrotation_cases=2, interface_nonrotation_cases=2
- combined_background_and_vestibular_cut: tangential_motion Δ=0.348656, mode_contrast Δ=-0.232951, shell_virtualization Δ=0.023175, protocol_transport Δ=0.086338, readout_nonrotation_cases=2, interface_nonrotation_cases=2
- preload_background_cut: tangential_motion Δ=0.001044, mode_contrast Δ=0.013931, shell_virtualization Δ=0.000147, protocol_transport Δ=-0.001045, readout_nonrotation_cases=1, interface_nonrotation_cases=0

- best direct downstream split: vestibular_rotation_tangential_gain_cut

## Working conclusion
In the current floating-regime baseline, preload-like background support still looks real as a body constraint, but it is not the strongest direct driver of downstream hardening. The strongest current direct split remains vestibular_rotation_tangential_gain. This sharpens the earlier v174-v175 statement rather than overturning it.

## Why this matters
The project no longer needs to keep asking whether the chain is floating. It now needs to separate background body preload from the more direct reader/interface feed that hardens rotation-side decoding.
