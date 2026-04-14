# Start Here - Next Workspace v167

## Current position

The project is currently in a **controlled return-to-mainline** phase.

The recent sequence is:
- v163: quantitative activation chain prototype
- v164: mainline implementation profile
- v165: activation transport profile
- v166: activation component profile
- v167: activation propagation chain map

## What changed in v167

v167 adds an explicit chain statement for dominant activation propagation:

- dynamic path: `motion_flow -> structural_coherence -> shell_virtualization -> protocol_transport`
- static fallback path: `stress_load -> stress_memory -> channelization -> protocol_transport`

## How to think about it

- `mechanical_sensor` and `process_state` remain **mainline/body-native leaning**
- `external_readout` and `interface_network` remain **reader-reorganized**
- `external_readout` is still the currently accepted boundary where reader
  reorganization becomes dominant

## Immediate next task after migration

Continue Stage-1, not Stage-2 expansion.

The next most useful task is:
- decompose `motion_flow` and `structural_coherence` into more primitive
  body-native carriers
- compare whether `stress_load` and `motion_flow` mix or compete under more
  diverse stimuli
