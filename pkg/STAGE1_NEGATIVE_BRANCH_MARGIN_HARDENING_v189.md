# STAGE1 NEGATIVE BRANCH MARGIN HARDENING v189

## Purpose
Target only the negative rotation branch (`rotation_z_neg`) after the current best direct-driver cut (`vestibular_rotation_tangential_gain_cut`).

This step does **not** rewrite bottom structure. It asks a narrower question:

> If we harden the readout-side classification margin, can we rescue the negative branch without materially changing shell virtualization?

## Hardening levels
- mild_margin_hardening = 0.02
- strong_margin_hardening = 0.08

## Headline results
- seedwise_original_labels = {'7': 'translation', '8': 'rotation'}
- seedwise_mild_rotation_rescue = {'7': True, '8': False}
- seedwise_strong_labels = {'7': 'rotation', '8': 'rotation'}
- mean_mild_classification_margin_gain = 0.013678
- mean_strong_classification_margin_gain = 0.065261
- mean_strong_shell_virtualization_gain = 0.0

## Interpretation
A small readout-side margin hardening is already enough to rescue `seed7` from `translation` back to `rotation`, while shell virtualization stays almost unchanged.

That means the next repair target is better described as **negative-branch classification softness** rather than a bottom-structure collapse.

## Engineering verdict
Do not rewrite the cell-sphere bottom structure first.
Prioritize targeted hardening of the negative-branch readout classification boundary.
