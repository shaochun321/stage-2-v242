# STAGE1 N160 EARLY-ROUTED SIGN CANDIDATE

## Goal
Inject an explicit early_sharp routing branch into the N160 richer nuisance decoder, using clean early_sharp cross-scale observables, while keeping gate/veto fixed and using the previous sparse candidate as fallback for non-early translation.

## Comparison on N160 richer nuisance panel

- current hybrid overall accuracy: 0.667
- current hybrid translation accuracy: 0.444
- early-routed candidate overall accuracy: 0.733
- early-routed candidate translation accuracy: 0.556

## Seen-scale richer translation sanity

- leave-one-seed-out accuracy over N64/N96/N128 richer translation panel: 0.685

## Route/sign keys

- early route keys: ['local_propagation_track_dissipation_load', 'discrete_channel_track_bandwidth_shell_3']
- early sign keys: ['layered_coupling_track_axisbal_x']

## Candidate per-case accuracy

- `baseline`: 1.000
- `rotation_z_pos_early_sharp`: 1.000
- `rotation_z_pos_late_soft`: 1.000
- `rotation_z_pos_mid_balanced`: 1.000
- `translation_x_neg_early_sharp`: 0.000
- `translation_x_neg_late_soft`: 1.000
- `translation_x_neg_mid_balanced`: 0.333
- `translation_x_pos_early_sharp`: 0.333
- `translation_x_pos_late_soft`: 0.667
- `translation_x_pos_mid_balanced`: 1.000

## Hard conclusion

- Explicit early_sharp routing improves the richer N160 nuisance probe over the current hybrid baseline.
- This candidate is still a readout-side experiment; it does not reopen the physical core.
- Promotion would require both better N160 nuisance performance and acceptable seen-scale richer-translation sanity.