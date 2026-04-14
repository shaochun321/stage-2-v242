# STAGE1_FREEZE_AND_STAGE2_LAUNCH_v194

## Status
- Stage-1 frozen: `True`
- Stage-2 launch ready: `True`
- Best direct driver: `vestibular_rotation_tangential_gain_cut`
- Negative-branch dominant readout subcomponent: `classification_margin`
- Shell0 first strong split layer: `mirror-shell/interface`

## What freezes now
- bottom precursor asymmetry remains a known boundary, not a new Stage-1 blocker
- shell-interface amplification remains measurable but demoted from mainline-redefining status
- negative-branch instability is treated as readout-side classification-boundary softness first

## Parallel work from now on
- freeze Stage-1 diagnosis
- tag source/legacy/protocol objects
- open Stage-2 as parallel constrained branch

## Source tag overlay
### bottom_native_candidates
- `force_density`
- `accel_norm`
- `compression`
- `sag`
- `radial_motion`
- `tangential_motion`

### process_organized_objects
- `force_index`
- `memory_force`
- `motion_index`
- `memory_motion`
- `mode_contrast`
- `motion_confidence`

### reader_reorganized_objects
- `channelization`
- `classification_margin`
- `shell_virtualization`

### interface_protocol_objects
- `protocol_transport`
- `propagation_coherence`
- `layer_relocation`

### legacy_or_historical_preference_tags
- `ground_contact_legacy`
- `preload_background`
- `anti_sag_background`
- `tangential_support_legacy`

## Stage-2 minimum launch map
- fixed anchors: `{'comparator': 'v62', 'boundary': 'v97', 'workspace': 'v125'}`
- launch mode: `parallel_branch_only`
- stage2 pytest baseline: `7 passed`

### minimum Stage-2 tasks
- source-tag overlay for legacy and constructed objects
- explicit lineage map for s0/o0/p0/r0/b0 cells
- keep shell0 placeholder in ledger rather than reopening Stage-1 deepening
- start one positive new task rather than more Stage-1 doubt

## Stop rule
- Do not open further Stage-1 deepening unless a Stage-2 launch task fails because of a missing physical lineage or a new failure mode appears.
- Move audit/history to implicit secondary position and treat v194 as transition package.

## Reading
This version is the transition package: freeze Stage-1 as a bounded chain pathology, tag object provenance, and move Stage-2 into a constrained physical-chain branch.
