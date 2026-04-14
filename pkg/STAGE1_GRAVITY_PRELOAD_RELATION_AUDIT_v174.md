# Stage-1 gravity preload relation audit v174

## What this version is for
This version does not open a new high-level theory branch. It consolidates v165/v168/v171/v172/v173 and asks a narrower question:

**Is the current bottom preference related to persistent gravity-bearing / anti-sag structure, or is it mainly being fed by a more specific tangential support source?**

## Short answer
**Partly yes, but not in the strongest direct sense.**

The evidence now supports a two-part picture:

1. **Gravity-bearing / anti-sag structure is likely a background preload field.**
   - In v168, the sensor-side family is dominated by `deformation_load` across all base stimuli.
   - This means the body-native layer is not behaving like a pure motion-only substrate; persistent load/shape terms matter.

2. **The strongest direct feed into reader/interface is currently not generic anti-gravity support, but a more specific vestibular/rotation-flavored tangential support source.**
   - In v172, support-side cuts suppress `shell_virtualization` / `protocol_transport` more than damping-side cuts.
   - In v173, the strongest single support source is `pure_vestibular_rotation_tangential_gain_cut`, not `pure_surface_tangential_gain_cut`.

## Why this matters
This means the current bottom preference is **not best described as "gravity directly decides the reader"**.
A better working description is:

- **gravity / anti-sag structure** -> background body preload / deformation regime
- **vestibular_rotation_tangential_gain** -> stronger direct feed into downstream reader/interface organization

## Evidence used
### v165 activation transport
- amplitude preserved cases: 5
- persistence preserved cases: 2
- chain statement: `body-native activation is best preserved as amplitude/persistence; support and location are compressed then reorganized upstream of external_readout`

### v168 body-native subcomponents
- sensor family counts: `{'deformation_load': 5}`
- process family counts: `{'structural_coherence': 5}`
- dominant sensor primitives: `[['accel_norm', 3], ['compression', 1], ['radial_motion', 2], ['tangential_motion', 4]]`
- dominant process primitives: `[['force_index', 1], ['memory_force', 1], ['memory_motion', 1], ['mode_contrast', 4], ['motion_confidence', 1], ['motion_index', 2]]`

Interpretation:
- Sensor-side dominance by `deformation_load` suggests persistent load / shape / anti-sag structure is real and not incidental.
- Process-side dominance by `structural_coherence` shows that this load-bearing substrate is reorganized before reader/interface.

### v171 simulator-level mixed support cut
Average dynamic deltas:
- sensor tangential motion reduction: 0.009738
- process mode_contrast drop: -0.011782
- readout shell_virtualization drop: 0.003107
- interface protocol_transport drop: 0.001601

Interpretation:
- Lowering tangential support can reduce downstream reader/interface quantities.
- Process `mode_contrast` does not simply mirror this drop, implying reorganization/compensation at the process layer.

### v172 intervention decomposition
Best shell/interface suppressor:
- `pure_tangential_support_cut`

Interpretation:
- Reader/interface depends more on support-side terms than on pure damping-side terms.

### v173 support source decomposition
Dominant single source:
- `pure_vestibular_rotation_tangential_gain_cut`

Intervention ranking:
[
  {
    "intervention": "pure_vestibular_rotation_tangential_gain_cut",
    "sensor_tangential_motion_reduction": 0.065022,
    "process_mode_contrast_drop": 0.034169,
    "readout_shell_virtualization_drop": 0.006216,
    "interface_protocol_transport_drop": 0.023073
  },
  {
    "intervention": "joint_support_reference_cut",
    "sensor_tangential_motion_reduction": 0.010109,
    "process_mode_contrast_drop": -0.014357,
    "readout_shell_virtualization_drop": 0.002689,
    "interface_protocol_transport_drop": 0.000782
  },
  {
    "intervention": "pure_surface_tangential_gain_cut",
    "sensor_tangential_motion_reduction": -0.000396,
    "process_mode_contrast_drop": -0.001941,
    "readout_shell_virtualization_drop": 0.000829,
    "interface_protocol_transport_drop": 6.3e-05
  }
]

Interpretation:
- The strongest single support source is vestibular/rotation tangential gain.
- Surface tangential gain alone is much weaker.

## Working conclusion
At the current evidence level, the most honest statement is:

> The current bottom preference is plausibly related to persistent gravity-bearing / anti-sag structure as a **background preload**, but the strongest **direct** downstream feed into `shell_virtualization` and `protocol_transport` is currently traced to `vestibular_rotation_tangential_gain`, not to generic surface anti-gravity support.

## What this is *not* claiming
- It does **not** prove a full biological gravity-resistance mechanism.
- It does **not** prove that process compensation is an evolved-style homeostasis module.
- It does **not** settle the final mechanism.

## Layer classification
This work remains a **Stage-1 mainline implementation profile / evidence audit**, not a new ontology layer.

## Next natural step
A good v175 would ask:

- Is `vestibular_rotation_tangential_gain` itself resting on a gravity-bearing preload field?
- Or is it largely independent once the body enters a dynamic regime?

That would require a two-factor experiment rather than another single-factor cut.
