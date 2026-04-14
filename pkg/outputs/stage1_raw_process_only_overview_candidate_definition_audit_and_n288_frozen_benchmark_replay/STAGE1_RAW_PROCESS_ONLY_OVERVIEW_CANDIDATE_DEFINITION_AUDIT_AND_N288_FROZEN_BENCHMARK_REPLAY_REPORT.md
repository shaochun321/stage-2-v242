# Stage-1 raw/process-only overview candidate-definition audit and frozen N288 harder benchmark replay

This protocol continues the v61 provenance audit by defining a compact overview/readout candidate from provenance-clean features only, then replaying that candidate on the frozen `N288 harder` benchmark family. The goal is not to chase a new score with readout-derived rescue, but to test whether a low-complexity pre-decision `Phi_main` can now be written in raw/process-only coordinates.

## Candidate-pool discipline
- candidate pool restricted to features whose provenance is `raw` or `process-derived`
- excluded names with obvious stimulus / sign / transition-count metadata (`stimulus_axes`, `linear_sign`, `rotation_sign`, `transition_counts`, `transition_state_counts`, `activation_events`, `deactivation_events`, `num_samples`)
- feature ranking performed on the seen panel only
- a two-key gate basis was required to avoid narrating a single perfect scalar as the whole overview layer

## Seen-only candidate-definition outcome
- seen panel sizes: `60` cases across scales `[64, 96, 128]` and seeds `[7, 8]`
- target replay sizes: `180` cases at scale `N288` across seeds `[7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]`
- only perfect single-feature coarse-gate seed in the filtered pool: `process_state_diagnostics.active_summary.mean_static_index`
- complementary seen-only gate key chosen by highest seen gate-margin among anchored perfect pairs: `interface_lineage_diagnostics.tracks.local_propagation_track.active_mean_signed_polarity`
- conservative continuous state-memory nontranslation key: `state_memory_diagnostics.peak_memory_trace_strength`
- best process-derived sign key: `interface_lineage_diagnostics.tracks.discrete_channel_track.active_family_axis_balance.dynamic_phasic_family.x`

### Frozen raw/process-only candidate
- gate keys: `process_state_diagnostics.active_summary.mean_static_index`, `interface_lineage_diagnostics.tracks.local_propagation_track.active_mean_signed_polarity`
- nontranslation key: `state_memory_diagnostics.peak_memory_trace_strength`
- sign key: `interface_lineage_diagnostics.tracks.discrete_channel_track.active_family_axis_balance.dynamic_phasic_family.x`

### Feature provenance
- `process_state_diagnostics.active_summary.mean_static_index` — provenance `process-derived`
- `interface_lineage_diagnostics.tracks.local_propagation_track.active_mean_signed_polarity` — provenance `process-derived`
- `state_memory_diagnostics.peak_memory_trace_strength` — provenance `process-derived`
- `interface_lineage_diagnostics.tracks.discrete_channel_track.active_family_axis_balance.dynamic_phasic_family.x` — provenance `process-derived`

## Seen-scale audit result
- seen overall: `1.000`
- seen translation: `1.000`
- seen errors: `0`

## Frozen N288 harder benchmark replay
- target overall: `1.000`
- target translation: `1.000`
- target errors: `0`

## Single-gate ablation note
- single-gate ablation key: `process_state_diagnostics.active_summary.mean_static_index`
- single-gate seen overall / translation: `1.000` / `1.000`
- single-gate target overall / translation: `0.978` / `1.000`
- single-gate target error count: `4`
- reading: a single scalar can look perfect on seen scales and still leak a narrow farther-scale rotation subset; v62 therefore freezes a two-key gate basis instead of narrating the first perfect scalar as a complete overview layer

## Representative class ranges on seen scales
### `process_state_diagnostics.active_summary.mean_static_index`
- baseline: mean `0.000000` / min `0.000000` / max `0.000000`
- rotation_z_pos: mean `0.207554` / min `0.154593` / max `0.247659`
- translation_x_neg: mean `0.410431` / min `0.377507` / max `0.441909`
- translation_x_pos: mean `0.424489` / min `0.405117` / max `0.440069`

### `interface_lineage_diagnostics.tracks.local_propagation_track.active_mean_signed_polarity`
- baseline: mean `0.000000` / min `0.000000` / max `0.000000`
- rotation_z_pos: mean `0.173396` / min `0.137683` / max `0.216367`
- translation_x_neg: mean `-0.018183` / min `-0.039228` / max `0.004556`
- translation_x_pos: mean `-0.017733` / min `-0.048142` / max `0.008688`

### `state_memory_diagnostics.peak_memory_trace_strength`
- baseline: mean `0.259337` / min `0.246786` / max `0.268044`
- rotation_z_pos: mean `0.515091` / min `0.467197` / max `0.561130`
- translation_x_neg: mean `0.261794` / min `0.246786` / max `0.282338`
- translation_x_pos: mean `0.263216` / min `0.240326` / max `0.306707`

### `interface_lineage_diagnostics.tracks.discrete_channel_track.active_family_axis_balance.dynamic_phasic_family.x`
- baseline: mean `0.000000` / min `0.000000` / max `0.000000`
- rotation_z_pos: mean `0.000498` / min `-0.007802` / max `0.019451`
- translation_x_neg: mean `0.419019` / min `0.334448` / max `0.477220`
- translation_x_pos: mean `-0.394278` / min `-0.476253` / max `-0.332009`

## Interpretation
- v62 is the first project result where a compact `Phi_main` candidate is built from provenance-clean summary coordinates only and still replays the frozen full `N288 harder` benchmark cleanly
- this materially strengthens the basis/projection reading of earlier farther-scale residual families: at least on the current benchmark family, clean process-derived observables are sufficient and readout-derived guards are no longer required to keep semantics recoverable
- the frozen v59-stack benchmark remains useful historical evidence, but it is no longer the only way the project can keep `N288 harder` clean

## Honest boundary
- the result is still benchmark-bound: it covers the frozen `N288 harder` family, not unrestricted all-scale generalization
- v62 does **not** prove that the substrate should be replaced before Stage 2; it argues the opposite: the current substrate still supports a cleaner observability route than v61 allowed
- the next honest pressure test is **outside** the frozen benchmark: a fresh farther unseen scale and/or broader nuisance replay under the frozen v62 candidate
