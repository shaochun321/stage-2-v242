# Stage-1 drift overview

## Why this module exists
This module treats drift as a first-class audit object instead of assuming every drift is a bug.

## Current project reading
- Drift is acceptable when it preserves semantic recoverability.
- Drift is dangerous when it pushes classes across the stage-1 gate boundary and forces branch errors.

## Gate coordinates used
Current tuned stage-1 gate uses:

- `discrete_channel_track_bandwidth_attenuation_shell_gradient_std`
- `discrete_channel_track_bandwidth_attenuation_shell_gradient_mean`
- `bundle_rotation_signal_mean`

## Mean gate-space margins by scale and label

| scale | label | mean d_T | mean d_NT | mean margin m=d_NT-d_T | branch side | full accuracy | stage-1 branch accuracy |
|---|---:|---:|---:|---:|---|---:|---:|
| N128 | baseline | 39.872 | 95.440 | 55.568 | translation | 0.000 | 0.000 |
| N128 | rotation_z_pos | 72.766 | 98.705 | 25.939 | translation | 0.000 | 0.000 |
| N128 | translation_x_neg | 33.245 | 78.990 | 45.745 | translation | 1.000 | 1.000 |
| N128 | translation_x_pos | 32.576 | 79.197 | 46.622 | translation | 1.000 | 1.000 |
| N64 | baseline | 13.399 | 8.807 | -4.592 | nontranslation | 1.000 | 1.000 |
| N64 | rotation_z_pos | 24.249 | 5.421 | -18.828 | nontranslation | 1.000 | 1.000 |
| N64 | translation_x_neg | 0.465 | 15.435 | 14.970 | translation | 1.000 | 1.000 |
| N64 | translation_x_pos | 0.958 | 14.954 | 13.996 | translation | 1.000 | 1.000 |
| N96 | baseline | 15.624 | 10.602 | -5.022 | nontranslation | 1.000 | 1.000 |
| N96 | rotation_z_pos | 33.964 | 16.877 | -17.087 | nontranslation | 1.000 | 1.000 |
| N96 | translation_x_neg | 0.956 | 17.598 | 16.642 | translation | 1.000 | 1.000 |
| N96 | translation_x_pos | 2.411 | 24.038 | 21.627 | translation | 1.000 | 1.000 |

## Drift classification by label

### baseline
- drift type: **semantic-breaking**
- branch sides: {"N128": "translation-side", "N64": "nontranslation-side", "N96": "nontranslation-side"}
- N64->N96 margin shift -0.431
- N96->N128 margin shift +60.590

### rotation_z_pos
- drift type: **semantic-breaking**
- branch sides: {"N128": "translation-side", "N64": "nontranslation-side", "N96": "nontranslation-side"}
- N64->N96 margin shift +1.741
- N96->N128 margin shift +43.026

### translation_x_neg
- drift type: **semantic-preserving**
- branch sides: {"N128": "translation-side", "N64": "translation-side", "N96": "translation-side"}
- N64->N96 margin shift +1.673
- N96->N128 margin shift +29.102

### translation_x_pos
- drift type: **semantic-preserving**
- branch sides: {"N128": "translation-side", "N64": "translation-side", "N96": "translation-side"}
- N64->N96 margin shift +7.631
- N96->N128 margin shift +24.995

## Stress-panel context

- minimal hierarchical decoder: N64 overall 0.952, N96 overall 0.810
- robust hierarchical decoder: N64 overall 0.952, N96 overall 0.857

## Theory handling notes
- **Observability / embedding**: use to reason about how many event channels are needed as scale grows.
- **Metric-tensor gate**: current gate uses an implicit Euclidean metric; a scale-aware Mahalanobis / learned metric is the next practical upgrade.
- **Renormalization**: keep only as an RG-like coarse-graining analogy for now, not as a validated project theorem.
- **Ricci-flow-like drift smoothing**: keep only as a speculative appendix idea about evolving the gate metric, not as evidence-backed mechanism.

## Hard conclusion
Drift is not uniformly bad. Translation-sign drift across N64/N96 can be repaired at the readout level, but N128 exposes a new scale-breaking stage-1 gate drift where baseline/rotation cross the translation boundary.
