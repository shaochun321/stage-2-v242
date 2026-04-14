# RESIDUAL CONDITION ATLAS — STAGE 1

## Why this file exists
This file prevents the project from sliding into a black-box loop of "new farther-scale residual appears -> invent a rescue -> move on".
The atlas records **where**, **when**, and **under which condition bundle** each residual appears.
Its purpose is not only to help rescue residuals, but to reveal whether residuals form reusable families.

This is a parallel workstream to the mainline overview-first validation path.
It does **not** replace the current mainline and it does **not** authorize target-scale tuning.

---

## Core rule
For every new farther-scale residual, do three things **before** proposing a new support rule:
1. record the residual in this atlas
2. classify the residual morphology
3. state the current best condition hypothesis

Only after that may the project study a controlled recovery candidate.

---

## What counts as a residual condition bundle
A residual condition bundle is the smallest known set of labels / observables / geometric facts that seem to co-occur with a residual.
Typical bundle dimensions:
- scale
- profile
- sign
- seed or seed-family id
- stage-1 gate margin
- stage-2 branch margin
- separator proximity / overreach
- timing ratios or trace-basis values
- whether the case still preserves sign coherence
- whether the case still lies inside the seen support band for that semantic family

The bundle is not assumed to be causal. It is the current best white-box description of the residual's habitat.

---

## Current atlas entries

### ATLAS-R1 — N224 negative late-soft gate-boundary residual
- canonical case: `N224 / seed 9 / translation_x_neg_late_soft -> baseline`
- morphology: **late-soft negative translation gate-boundary drift**
- separator status: not triggered
- sign status: negative sign coherence preserved
- basis reading: current 5-key gate basis drifted toward nontranslation
- current best interpretation: low-energy negative translation remained semantically present but moved close to the baseline boundary under farther scale
- current support status: **recoverable** with seen-scale-only negative sign-aware fallback
- project lesson: this family looks like a **bridgeable gate miss**, not a collapse

### ATLAS-R2 — N224 positive late-balanced basis miss
- canonical case: `N224 / seed 9 / translation_x_pos_late_balanced -> baseline`
- morphology: **positive late-balanced basis miss**
- separator status: not triggered
- sign status: positive sign coherence preserved
- basis reading: gate support fell outside the seen `translation_x_pos_late_balanced` support geometry
- current best interpretation: this family is better understood as a **projection / basis miss** than as a symmetric sign twin of R1
- current support status: **recoverable** with a low-complexity trace-basis bridge selected on seen scales only
- project lesson: do not mechanically mirror negative rescue rules into positive rescue rules

### ATLAS-R3 — N288 separator overreach into true translation
- canonical case: `N288 / seed 7 / translation_x_neg_early_sharp -> rotation_z_pos`
- morphology: **separator overreach into true translation**
- separator status: triggered too aggressively
- sign status: negative sign coherence preserved before separator action
- basis reading: the mainline geometry still prefers translation, but the farther-scale separator crosses into true-translation territory
- current best interpretation: first beyond-N256 evidence that the current separator may have an overreach boundary under some early-sharp negative conditions
- current support status: **unresolved**
- project lesson: not every farther-scale error is a gate miss; some are support-layer boundary overshoot

### ATLAS-R4 — N288 baseline-edge leak into translation
- canonical case: `N288 / seed 8 / baseline -> translation_x_pos`
- morphology: **baseline edge leak into translation**
- separator status: irrelevant / quiet
- sign status: positive sign branch is only entered after baseline already leaked into translation
- basis reading: baseline sits too close to the translation branch under farther-scale standard richer-profile conditions
- current best interpretation: this family is a clean **baseline-to-translation gate leak**, not a rotation issue
- current support status: **unresolved**
- project lesson: farther-scale deterioration may create false-positive translation, not only false-negative translation

---

## Atlas usage discipline
When a new residual appears, answer these questions in order:
1. Is it a member of an existing atlas family?
2. If yes, does it strengthen or weaken the current family hypothesis?
3. If no, does it justify a new atlas entry?
4. Does the residual look recoverable within current basis geometry, or does it suggest a basis miss?
5. Should the next move be a support rule study, a basis study, or a physical/observability audit?

---

## What the atlas is for
The atlas serves four purposes:
1. prevent black-box drift
2. separate recovery work from explanation work
3. expose when different scales are producing the same residual family
4. preserve evidence that some residuals may be more informative than their immediate classification error suggests

---

## Boundary
The atlas is descriptive first.
It may motivate support studies or basis studies, but it is **not** itself a license to tune on target-scale labels.
