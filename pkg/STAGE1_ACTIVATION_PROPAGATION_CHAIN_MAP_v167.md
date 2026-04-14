# Stage-1 Activation Propagation Chain Map v167

## What this adds beyond v166

v166 identified which **activation components** dominate at each stage. v167 adds a
**chain map**: it tracks which dominant component at one stage most often becomes
which dominant component at the next stage.

This remains a **mainline implementation profile**, not a new ontology layer and not
an audit extension.

## Current dominant propagation families

### Dynamic stimuli family
For `translation_x_pos`, `translation_x_neg`, `rotation_z_pos`, and `rotation_z_neg`:

- `mechanical_sensor`: `motion_flow`
- `process_state`: `structural_coherence`
- `external_readout`: `shell_virtualization`
- `interface_network`: `protocol_transport`

Chain:

`motion_flow -> structural_coherence -> shell_virtualization -> protocol_transport`

Interpretation:
- body-native activation is first expressed as motion-dominant local change
- the process layer compresses that into structural/mode coherence
- the readout layer re-expresses it as shell-organized virtual structure
- the interface layer recodes it again as protocol transport

### Static fallback family
For `floating_static`:

- `mechanical_sensor`: `stress_load`
- `process_state`: `stress_memory`
- `external_readout`: `channelization`
- `interface_network`: `protocol_transport`

Chain:

`stress_load -> stress_memory -> channelization -> protocol_transport`

Interpretation:
- static baseline does not primarily propagate as motion
- it remains closer to stress/load and memory-like retention before entering the
  same protocol transport endpoint

## Why this matters

v164 showed that reader reorganization starts at `external_readout`.

v165 showed that the most stable quantitative carrier is still `amplitude`, while
`support/location` are reorganized upstream.

v167 adds a more explicit statement:

- **body-native dynamic activation is currently best described as**
  `motion_flow -> structural_coherence`
- **reader-reorganized activation is currently best described as**
  `shell_virtualization -> protocol_transport`

This helps separate:
- what the body seems to generate and preserve on its own
- what the reader/interface stack later constructs for transport and interpretation

## Current engineering conclusion

Treat the following as the current mainline chain hypothesis:

- dynamic mainline: `motion_flow -> structural_coherence`
- static mainline fallback: `stress_load -> stress_memory`
- reader boundary: `external_readout`
- interface endpoint: `protocol_transport`

Do not promote `shell_virtualization` or `protocol_transport` to body-native facts.
They remain reader/interface-level organization products.
