# RESIDUAL CONDITION ATLAS — STAGE 1 (v59)

## Current named farther-scale residual families

### ATLAS-R1 — N224 negative late-soft gate-boundary residual
- canonical case: `N224 / seed 9 / translation_x_neg_late_soft -> baseline`
- status: recoverable controlled family

### ATLAS-R2 — N224 positive late-balanced basis miss
- canonical case: `N224 / seed 9 / translation_x_pos_late_balanced -> baseline`
- status: recoverable controlled family

### ATLAS-R3 — N288 separator overreach into true translation
- canonical case: `N288 / seed 7 / translation_x_neg_early_sharp -> rotation_z_pos`
- status: recoverable controlled family via negative translation-margin guard

### ATLAS-R4 — N288 baseline-edge leak into translation
- canonical case: `N288 / seed 8 / baseline -> translation_x_pos`
- status: recoverable controlled family via baseline-support guard

### ATLAS-R5 — N288 positive separator overreach into true translation
- canonical case: `N288 / seed 7 / translation_x_pos_mid_sharp -> rotation_z_pos`
- status: recoverable controlled family via positive translation-margin guard

### ATLAS-R6 — N288 harder negative guard overreach into true rotation
- status: recoverable controlled family via negative guard overreach restore

### ATLAS-R7 — N288 phase2 positive guard overreach into true rotation
- canonical cases:
  - `N288 / seed 19 / rotation_z_pos_mid_sharp -> translation_x_pos`
  - `N288 / seed 23 / rotation_z_pos_mid_sharp -> translation_x_pos`
- morphology: **positive mid-sharp guard overreach into true rotation**
- separator status: suppressed by positive translation-margin guard
- current best interpretation: the carried-forward positive translation-margin guard is too permissive for a farther-scale high-curl mid-sharp rotation subset
- current support status: **recoverable controlled family**
- verified recovery: `positive_guard_overreach_restore` with `hhd_curl_energy_peak_abs > 3.8`
- v57 raw validation outcome: both repeated phase-2 cases restored cleanly without seen-scale pollution

### ATLAS-R8 — N288 phase2 negative early-soft spill to baseline
- canonical case: `N288 / seed 21 / translation_x_neg_early_soft -> baseline`
- morphology: **negative early-soft gate/basis spill into baseline with strong negative sign coherence and supported trace-basis mass**
- separator status: quiet
- current best interpretation: the sample exits the compact gate support before the carried-forward negative fallback can act, but it still sits inside a seen negative-translation trace band
- current support status: **recoverable controlled family**
- verified recovery: `negative_trace_basis_bridge`
  - requires final and pre-sign-aware prediction `baseline`
  - requires `hhd_curl_energy_peak_abs <= 2.805122`
  - requires `neg_over_pos_sign_ratio <= 0.402403` with `sign_distance_neg < sign_distance_pos`
  - requires `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index >= 1.350000`
- v59 raw validation outcome: seen rows stay clean, the bridge activates exactly once on the canonical phase-2 case, and the phase-2 panel clears to `1.000 / 1.000`

## v59 update
`R8` is now a verified recoverable controlled family on the phase-2 target panel.
Practical consequence:
- the immediate next task is no longer `R8` candidate design
- the next honest step is a **consolidated fresh raw replay** of the full `N288 harder` target family under the fixed v59 stack
- only after that replay should the project freeze the `N288` line and move to provenance-oriented work


## v60 update
The full `N288 harder` target family (`seeds 7-24`) now clears under a consolidated fresh raw replay of the fixed v59 stack.
Practical consequence:
- `R7` and `R8` remain verified recoverable controlled families
- the earlier broader seeds do not reopen the line after the `R8` bridge is added
- `N288 harder` may now be frozen as a **controlled farther-scale benchmark**
- the next authoritative task is **Stage-1.5 measurement / overview provenance audit**, not new N288 score repair



## v61 update
The provenance audit does **not** change the atlas statuses of `R1`–`R8`.
Practical consequence:
- the atlas remains the correct family ledger for the frozen farther-scale benchmark
- but benchmark closure no longer implies that the current core overview basis is clean enough to be promoted as `Phi_main`
- the next authoritative task is therefore **not** atlas expansion and **not** Stage-2 hypothesis inflation, but a raw/process-only overview candidate-definition audit
## v62 update
Historical atlas status remains:
- `R7` and `R8` were real named farther-scale families under the fixed v59 stack benchmark

New relation note from v62:
- the frozen full `N288 harder` family replays cleanly under a compact process-derived candidate with no readout-derived overview coordinates

Interpretation consequence:
- atlas history is retained
- but the weight shifts toward the reading that `R7` / `R8` were candidate-sensitive projection families rather than immediate evidence of hard physical disappearance

Operational consequence:
- the atlas remains a historical governance record
- the next fresh atlas work should be done against failures that survive the frozen v62 candidate, not only against failures from the older contaminated basis
## v63 update
No new named farther-scale residual family has appeared on the fresh `N384 harder` seed-expansion panel under the frozen v62 candidate.
Practical consequence:
- the atlas remains historically valid but operationally unchanged
- the next atlas-worthy entries should come from grammar-shifted nuisance or genuinely harsher farther unseen conditions, not from replaying the same current harder family alone


## v65 update
No new named farther-scale residual family has appeared on the current `N384` grammar-shift scout panel under the frozen v62 candidate.
Practical consequence:
- the atlas front line remains unchanged
- the next residual families, if they appear, are more likely to come from completing grammar-shift seed expansion or from a farther / richer family than from the currently tested scout panel

## v66 atlas note
No new named farther-scale residual family appears on the completed `N384` grammar-shift seed expansion under the frozen v62 candidate.

Practical consequence:
- the atlas remains unchanged through this panel
- the next named family, if one appears, is more likely to come from a second grammar family or a farther / richer observability stress than from this completed family



## V67 update
No new farther-scale residual family was added by the second `N384` grammar-family scout (`early_balanced / mid_soft / late_sharp`, seeds `15-18`).


## v68 update
No new named residual family appears on the second farther unseen grammar family seed expansion (`N384`, `early_balanced / mid_soft / late_sharp`, seeds `15-22`) under the frozen v62 process-only candidate.
Practical consequence:
- appendix-level `Phi`-family / `k` diagnostics may now be opened from a position of bounded stability rather than emergency repair
