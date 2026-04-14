# STAGE1 N160 SEEN-SCALE EARLY-TRANSLATION RESCUE CANDIDATE

## Goal
Replace the earlier probe-informed early-translation rescue with a clean rule derived only from seen scales (64/96/128), then test it on N160 richer nuisance.

## Clean derivation inputs
- route keys (seen-scale richer-profile): ['local_propagation_track_dissipation_load', 'discrete_channel_track_bandwidth_shell_3']
- rescue keys (seen-scale early_sharp translation-vs-rotation): ['layered_coupling_track_circulation_span']
- early_sharp sign keys (seen-scale translation-only): ['discrete_channel_track_circulation_strength']

## N160 richer nuisance comparison

- baseline hybrid overall accuracy: 0.667
- baseline hybrid translation accuracy: 0.444
- clean seen-scale candidate overall accuracy: 0.733
- clean seen-scale candidate translation accuracy: 0.556

## Candidate per-case accuracy

- `baseline`: 1.000
- `rotation_z_pos_early_sharp`: 1.000
- `rotation_z_pos_late_soft`: 1.000
- `rotation_z_pos_mid_balanced`: 1.000
- `translation_x_neg_early_sharp`: 0.667
- `translation_x_neg_late_soft`: 0.333
- `translation_x_neg_mid_balanced`: 1.000
- `translation_x_pos_early_sharp`: 0.333
- `translation_x_pos_late_soft`: 0.333
- `translation_x_pos_mid_balanced`: 0.667

## Hard conclusion

- A clean seen-scale-derived rescue rule is possible and does improve some vetoed early_sharp translation samples.
- However, on the current N160 richer-nuisance panel it remains materially weaker than the earlier probe-informed rescue branch.
- This means the project still lacks a clean cross-scale derivation of the early-translation rescue rule.
- The probe-informed rescue remains a useful emergency branch, but not a promotable mainline mechanism.