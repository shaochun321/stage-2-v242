# STAGE1 POSITIVE NEGATIVE BRANCH SPLIT v186

## Purpose
Use the current best direct-driver cut (`vestibular_rotation_tangential_gain_cut`) and split downstream fragility into:
- `rotation_z_pos`
- `rotation_z_neg`

## Headline
- Highest combined fragility branch: `rotation_z_pos`
- Readout-first fragility branch: `rotation_z_neg`
- Interface-first fragility branch: `rotation_z_pos`

## Branch means

### rotation_z_pos
- mean_readout_shell_virtualization_drop: 0.005435
- mean_interface_protocol_transport_drop: 0.087484
- mean_combined_fragility: 0.092918
- dominant_failure_layer_consensus: interface_first

### rotation_z_neg
- mean_readout_shell_virtualization_drop: 0.040743
- mean_interface_protocol_transport_drop: 0.007608
- mean_combined_fragility: 0.048351
- dominant_failure_layer_consensus: interface_first

## Interpretation
The current direct-driver is already fixed by v184. v186 does not ask who drives downstream hardening; it asks which rotation branch fails first and in which downstream layer that fragility is most visible.
