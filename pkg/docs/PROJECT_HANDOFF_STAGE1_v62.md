# PROJECT HANDOFF — STAGE 1 (v62)

## Current authoritative status
- benchmark reference: **frozen `N288 harder` benchmark**
- historical fixed stack benchmark: **v59 stack**, still useful as a controlled recoverability reference
- new mainline candidate: **raw/process-only overview-first candidate**
- the v62 candidate is **provenance-clean at the promoted-feature level**: all four promoted coordinates are `process-derived`
- seen panel remains `1.000 / 1.000`
- frozen full `N288 harder` benchmark replay also reaches `1.000 / 1.000`

## What v62 actually did
v62 executed the authoritative next task from v61:
- built fresh seen raw panels for `N64/N96/N128`, seeds `7,8`
- built a fresh frozen `N288 harder` replay panel for seeds `7-24`
- ran a seen-only candidate-definition audit under provenance-clean feature constraints
- froze a compact process-only candidate and replayed it on the frozen full `N288 harder` family

## Frozen v62 candidate
- gate keys:
  - `process_state_diagnostics.active_summary.mean_static_index`
  - `interface_lineage_diagnostics.tracks.local_propagation_track.active_mean_signed_polarity`
- nontranslation key:
  - `state_memory_diagnostics.peak_memory_trace_strength`
- sign key:
  - `interface_lineage_diagnostics.tracks.discrete_channel_track.active_family_axis_balance.dynamic_phasic_family.x`

## What v62 established
- the project now has a compact `Phi_main` candidate that does **not** depend on `readout_trace` or `interface_trace`-derived overview features
- this provenance-clean candidate keeps the seen panel clean: `1.000 / 1.000`
- the same frozen candidate also replays the frozen full `N288 harder` benchmark cleanly: `1.000 / 1.000`
- a single perfect-seen scalar gate is **not** enough by itself; the single-gate ablation drops to overall `0.978` on the frozen target benchmark with four late-balanced rotation leaks

## Current honest boundary
v62 is a major interpretive shift, but not a license for overclaiming.
- it is still a **benchmark-bounded** result, not proof of unrestricted all-scale invariance
- it does **not** imply the physical core should be rewritten before Stage 2
- it does **not** prove that richer Stage-2 substrates are unnecessary
- it does prove that v61's provenance problem can be resolved **without** rewriting the simulator first

## Authoritative next task
**Pressure-test the frozen v62 raw/process-only candidate outside the frozen benchmark.**
Recommended order:
1. run a fresh farther unseen scale panel beyond `N288`
2. add broader nuisance / seed coverage under the frozen v62 candidate
3. only after that decide whether Stage 2 should begin as a parallel branch on a frozen Stage-1 comparator substrate
