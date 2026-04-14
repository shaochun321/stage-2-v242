# STAGE1 N160 RICHER NUISANCE CANDIDATE AUDIT

## Goal
Test whether the current N160 probe-informed profile-aware sparse sign candidate survives a richer nuisance panel at the same unseen scale without retuning gate behavior.

## Status
- candidate remains **candidate_only_not_promoted**
- this audit checks whether the candidate is only memorizing the original N160 panel or can handle unseen nuisance profiles at the same scale

## Overall comparison on richer N160 nuisance panel

- current hybrid overall accuracy: 0.667
- current hybrid translation accuracy: 0.444
- candidate overall accuracy: 0.733
- candidate translation accuracy: 0.556

## Seen-scale translation-only sanity

- leave-one-seed-out accuracy over N64/N96/N128 translation-only panel: 0.694

## Current hybrid per-case accuracy

- `baseline`: 1.000
- `rotation_z_pos_early_sharp`: 1.000
- `rotation_z_pos_late_soft`: 1.000
- `rotation_z_pos_mid_balanced`: 1.000
- `translation_x_neg_early_sharp`: 0.000
- `translation_x_neg_late_soft`: 0.333
- `translation_x_neg_mid_balanced`: 1.000
- `translation_x_pos_early_sharp`: 0.333
- `translation_x_pos_late_soft`: 0.333
- `translation_x_pos_mid_balanced`: 0.667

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

Interpretation:
- candidate improves the richer nuisance probe at N160
- the result should still be treated as validation of a probe-informed branch, not as automatic promotion to mainline
- promotion would require success on farther unseen scale or a cleaner derivation without using the N160 probe for branch selection