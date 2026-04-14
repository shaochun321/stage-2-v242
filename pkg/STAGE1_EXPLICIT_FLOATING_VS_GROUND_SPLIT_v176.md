# Stage-1 explicit floating-vs-ground split v176

## What this does
This version does not invent a new decoder. It compares the **current floating-regime chain** against **historical early outputs** that likely still carry touch-ground legacy. The goal is to separate:

- findings that still look robust in the current floating regime, and
- findings that may mostly reflect older ground-contact-biased reading logic.

## Current floating-regime side
From v174-v175:

- gravity preload background supported: **True**
- gravity as primary reader driver supported: **False**
- current best direct reader/interface feed: **pure_vestibular_rotation_tangential_gain_cut**
- support strength order: **pure_vestibular_rotation_tangential_gain_cut, joint_support_reference_cut, pure_surface_tangential_gain_cut**

Interpretation: preload/anti-sag is still plausible as a **background constraint**, but not as the strongest direct reader feed.

## Historical early-output side
### HHD-lite candidate
- seen-scale overall accuracy: **0.717**
- seen-scale translation accuracy: **0.639**
- N160 overall accuracy: **0.950**
- N160 translation accuracy: **1.000**
- seen-scale baseline leaking into translation: **3/6**
- target baseline leaking into translation: **1/2**

The fixed overview route is built around divergence/curl proxies rather than the current body-native activation chain. Its remaining failure is explicitly a baseline sample leaking into translation. This looks compatible with a historical regime where baseline/translation separation was still entangled with older ground-touch style structure. fileciteturn17file0turn17file1

### Hierarchical stress robust audit
- N64 overall / translation accuracy: **0.952 / 0.917**
- N96 overall / translation accuracy: **0.857 / 0.917**
- translation-group keys emphasize:
  - swirl/circulation family shell 0
  - swirl/circulation family inner level
  - bandwidth shell 2
- sign keys emphasize circvec/source_circ_z and dynamic phasic shell 2 logic

This is a strong nuisance-robust decoder candidate, but it is still explicitly centered on shell/circulation/bandwidth structure. That makes it useful as historical evidence, not yet as the cleanest description of the current floating-regime body-native chain. fileciteturn17file3turn17file2

## Working split
### Better current floating-regime candidates
- vestibular_rotation_tangential_gain
- mode_contrast reorganization
- protocol_transport downstream feed

### Higher legacy-contamination-risk candidates
- swirl/circulation family shell 0
- swirl/circulation family inner level
- bandwidth shell 2
- transfer_std
- circvec_z / source_circ_z sign logic
- compression / sag / surface anti-sag support / floor-coupled tangential stabilization

## Working conclusion
The current floating-regime chain and the historical early outputs should **not** be treated as one undifferentiated evidence pool.

More cautiously:
- early shell/circulation/bandwidth-heavy decoder logic is historically valuable but likely carries **touch-ground legacy risk**;
- current floating-regime direct-feed claims still point most strongly toward **vestibular_rotation_tangential_gain**;
- preload / anti-sag remains a **background-constraint hypothesis**, not a promoted final mechanism.

## What to do next
Use the corresponding early full engineering package to rerun a matched **floating-vs-ground protocol** on the same dynamic stimulus panel. That is the clean next step before promoting any preload-related mechanism.
