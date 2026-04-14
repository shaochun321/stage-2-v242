# Stage-1 Simulator Intervention Tracing v171

This step moves from surrogate semi-intervention to a small simulator-level intervention. It reruns the process protocol after increasing tangential damping terms and compares baseline vs intervention outputs.

## Intervention
- name: tangential_support_cut_with_light_damping
- band tangential damping x 1.1
- shell tangential damping x 1.1
- floor tangential damping x 1.05

## Average dynamic effect
- tangential_motion reduction: 0.009738
- mode_contrast signed delta (baseline - intervention): -0.011782
- shell_virtualization drop: 0.003107
- protocol_transport drop: 0.001601

- caution: This is closer to causal tracing than v170 because it reruns the simulator, but it is still a small parameter intervention rather than an isolated primitive generator knockout. In the current baseline it reduces tangential motion and downstream reader transport while process mode_contrast partially rebounds, suggesting compensation at the process layer.
