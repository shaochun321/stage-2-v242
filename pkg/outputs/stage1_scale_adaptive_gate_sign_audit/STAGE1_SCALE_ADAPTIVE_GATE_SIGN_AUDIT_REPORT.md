# Stage-1 scale-adaptive gate+sign audit

Goal: keep the tuned N64/N96 stressed-panel separation while repairing the N128 stage-1 scale drift entirely at the external readout layer.

Decoder structure:
- stage 1: existing tuned translation-vs-nontranslation gate (N64-trained)
- stage 1.5: panel-adaptive veto on `discrete_channel_track_transfer_std` using the largest-gap rule
- stage 2 nontranslation: baseline vs rotation using `discrete_channel_track_transfer_std` + `bundle_rotation_signal_mean`
- stage 2 translation (calibration regime N64/N96): keep the legacy tuned sign branch
  - discrete_channel_track_source_circ_z
  - local_propagation_track_dynamic_phasic_family_shell_2
  - bundle_rotation_signal_mean
- stage 2 translation (beyond calibration regime): hand off to scale-adaptive sign prototypes fit on N64/N96 using:
  - layered_coupling_track_source_circ_z
  - discrete_channel_track_source_dir_x

Veto key: `discrete_channel_track_transfer_std`
Veto gap threshold: `0.8`

## N64 gate compatibility leave-one-seed-out

- overall accuracy: 1.000
- translation accuracy: 1.000
- veto thresholds: [None, None, None]

### By case

- baseline (baseline): 1.000
- rotation_z_pos_early_soft (rotation_z_pos): 1.000
- rotation_z_pos_late_sharp (rotation_z_pos): 1.000
- translation_x_neg_early_soft (translation_x_neg): 1.000
- translation_x_neg_late_sharp (translation_x_neg): 1.000
- translation_x_pos_early_soft (translation_x_pos): 1.000
- translation_x_pos_late_sharp (translation_x_pos): 1.000

## N96 seen-scale check

- overall accuracy: 1.000
- translation accuracy: 1.000
- veto threshold: None

### By case

- baseline (baseline): 1.000
- rotation_z_pos_early_soft (rotation_z_pos): 1.000
- rotation_z_pos_late_sharp (rotation_z_pos): 1.000
- translation_x_neg_early_soft (translation_x_neg): 1.000
- translation_x_neg_late_sharp (translation_x_neg): 1.000
- translation_x_pos_early_soft (translation_x_pos): 1.000
- translation_x_pos_late_sharp (translation_x_pos): 1.000

## N128 unseen-scale probe

- overall accuracy: 1.000
- translation accuracy: 1.000
- veto threshold: -1.866719823670675

### By case

- baseline (baseline): 1.000
- rotation_z_pos_early_soft (rotation_z_pos): 1.000
- rotation_z_pos_late_sharp (rotation_z_pos): 1.000
- translation_x_neg_early_soft (translation_x_neg): 1.000
- translation_x_neg_late_sharp (translation_x_neg): 1.000
- translation_x_pos_early_soft (translation_x_pos): 1.000
- translation_x_pos_late_sharp (translation_x_pos): 1.000

## Hard conclusion

- the N128 failure is no longer a hard barrier on the current stressed panel
- a panel-adaptive veto can restore baseline/rotation separation before the translation branch
- a two-feature scale-adaptive sign prototype can then preserve translation sign out to N128
- this pushes the front-line problem forward again: the next check is whether the same decoder survives richer nuisance or larger unseen scales without retuning