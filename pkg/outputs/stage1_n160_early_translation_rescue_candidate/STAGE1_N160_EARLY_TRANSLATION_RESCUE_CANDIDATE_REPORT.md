# STAGE1 N160 EARLY-TRANSLATION RESCUE CANDIDATE

## Goal
Repair the N160 richer-nuisance early_sharp failures without reopening the physical core by rescuing only the vetoed early_sharp translation samples that are separable from early_sharp rotation at the readout layer.

## Comparison on N160 richer nuisance panel

- current hybrid overall accuracy: 0.667
- current hybrid translation accuracy: 0.444
- rescue candidate overall accuracy: 0.867
- rescue candidate translation accuracy: 0.778

## Rescue mechanism

- rescue key: `local_propagation_track_transfer_shell_2`
- rescue threshold: 1.162992
- rescue sign: -1
- rescued early_sharp sign key: `layered_coupling_track_dir_x`

## Candidate per-case accuracy

- `baseline`: 1.000
- `rotation_z_pos_early_sharp`: 1.000
- `rotation_z_pos_late_soft`: 1.000
- `rotation_z_pos_mid_balanced`: 1.000
- `translation_x_neg_early_sharp`: 0.667
- `translation_x_neg_late_soft`: 1.000
- `translation_x_neg_mid_balanced`: 0.333
- `translation_x_pos_early_sharp`: 1.000
- `translation_x_pos_late_soft`: 0.667
- `translation_x_pos_mid_balanced`: 1.000

## Hard conclusion

- The richer-nuisance early_sharp failure is not just a sign-observability problem; it is strongly coupled to the stage-1 veto logic.
- A probe-informed rescue key can recover the vetoed early_sharp positives without reopening the physical core.
- This candidate still remains **candidate only** because the rescue key and threshold are chosen on the N160 overlap itself.
- The next clean promotion path would require finding a seen-scale or cross-scale derivation of the rescue observable/threshold, or validating the same rescue rule at a farther unseen scale.