# Stage-1 hierarchical stress audit

Goal: test whether the minimal hierarchical external readout survives richer nuisance variations while the semantic class stays the same.

Training reference: N64 minimal panel only.

## N64

- overall accuracy: 0.952
- translation accuracy: 0.917

### By case

- baseline (baseline): 1.000
- rotation_z_pos_early_soft (rotation_z_pos): 1.000
- rotation_z_pos_late_sharp (rotation_z_pos): 1.000
- translation_x_neg_early_soft (translation_x_neg): 1.000
- translation_x_neg_late_sharp (translation_x_neg): 1.000
- translation_x_pos_early_soft (translation_x_pos): 0.667
- translation_x_pos_late_sharp (translation_x_pos): 1.000

## N96

- overall accuracy: 0.810
- translation accuracy: 0.833

### By case

- baseline (baseline): 1.000
- rotation_z_pos_early_soft (rotation_z_pos): 1.000
- rotation_z_pos_late_sharp (rotation_z_pos): 0.333
- translation_x_neg_early_soft (translation_x_neg): 1.000
- translation_x_neg_late_sharp (translation_x_neg): 0.667
- translation_x_pos_early_soft (translation_x_pos): 1.000
- translation_x_pos_late_sharp (translation_x_pos): 0.667
