# PROJECT HANDOFF — STAGE 1 (v61)

## Current authoritative status
- mainline architecture: **overview-first benchmark**
- fixed farther-scale stack: **v59 stack**
- `ATLAS-R7` and `ATLAS-R8` remain **recoverable controlled families** on the frozen farther-scale benchmark
- the full `N288 harder` target family remains **fully clean** under the fixed v59 stack benchmark reference
- Stage-1.5 provenance audit now establishes that the current promoted `Phi_main` is **not provenance-clean**

## What v61 actually did
v61 executed the authoritative next task from v60:
- performed a code-level provenance audit of every promoted feature used by the fixed v59 stack
- rebuilt a **representative seen+N288 audit sample** (`N64/N96/N128`, seed `7`; `N288`, seed `21`) to verify emitted traces and summary schema
- checked the current summary reservoir and classified its numeric fields into `raw`, `process-derived`, `readout-derived`, and `config`

## What v61 established
- the current benchmark still stands: v60's full-`N288 harder` clean replay remains the authoritative farther-scale benchmark reference
- but the current promoted `Phi_main` is **not** clean enough to be narrated as a pre-decision observable mapping
- specifically, the core gate/sign/separator basis is built from overview features extracted from `interface_trace`
- and `interface_trace` is built with `readout_trace`, so the current core overview basis is **readout-derived**
- the carried support trace family is cleaner: the feature
  `interface_temporal_diagnostics.tracks.discrete_channel_track.active_families.dynamic_phasic_family.mean_centroid_shell_index`
  is **process-derived**, not readout-derived
- the rebuilt audit sample confirms that the current emitted files already contain enough raw/process traces to define the next branch offline

## Current honest boundary
v61 is **not** a new semantic benchmark and it does **not** reopen the v60 farther-scale result.
It only sharpens the interpretation boundary:
- the full `N288 harder` benchmark remains valid as a **controlled recoverability benchmark**
- it is **not yet** a promotable proof that a clean pre-decision `Phi_main` has been found
- v61 also does **not yet** provide the replacement raw/process-only overview candidate

## Authoritative next task
**Run a raw/process-only overview candidate-definition audit on seen scales only, then replay it against the frozen `N288 harder` benchmark.**
Minimum discipline:
- do **not** use `readout_trace`
- do **not** use `interface_trace`-derived overview features in the new candidate
- build the candidate from raw or process-derived traces only (`sensor_trace`, `sensor_nodes`, `motion_state_trace`, `interface_network_trace`, `interface_temporal_trace`, or stricter raw-only subsets)
- keep Stage-2 hypothesis language appendix-only until that audit exists
