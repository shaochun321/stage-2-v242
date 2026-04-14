# Stage-1 Semi-Intervention Tracing v170

This step moves from primitive attribution toward a surrogate semi-intervention. It reduces one sensor primitive by 10% and predicts the downstream change in process/readout/interface primitives.

## What v170 is
- still mainline-side, not an audit extension
- a semi-intervention over primitive vectors
- more causal than naming, but not yet full simulator-level ablation

## Strongest sensor -> mode_contrast links
- tangential_motion -> mode_contrast (weight=0.371058)
- accel_norm -> mode_contrast (weight=0.272987)
- radial_motion -> mode_contrast (weight=0.262855)
- compression -> mode_contrast (weight=0.136219)
- sag -> mode_contrast (weight=0.132764)
- force_density -> mode_contrast (weight=0.061607)

## Average intervention effects across dynamic cases
- tangential_motion: Δmode_contrast=0.025012, Δshell_virtualization=0.021666, Δprotocol_transport=0.015524
- accel_norm: Δmode_contrast=0.017243, Δshell_virtualization=0.013373, Δprotocol_transport=0.0093
- compression: Δmode_contrast=0.006811, Δshell_virtualization=0.009557, Δprotocol_transport=0.007668
- sag: Δmode_contrast=0.006755, Δshell_virtualization=0.009251, Δprotocol_transport=0.007386

- caution: This is a surrogate semi-intervention over derived primitive vectors, not a full simulator-level causal ablation.
