# PHILOSOPHY AND DEFINITIONS — STAGE 1

## Why this file exists
This file records the project's working definitions and philosophical boundaries in plain language.
It exists because the project has repeatedly lost context when conversations restarted.
These definitions are not decoration. They constrain what the project is allowed to optimize and what counts as progress.

## Matter-first / physical-computation-first stance
The project assumes:
- material organization comes first
- physical response comes first
- symbols come later
- symbolic labels are not privileged ground truth at the cell-sphere layer

The working belief is:
- the cell sphere, foam mesh, and interface bundles together form a physical information unit
- this unit is allowed to generate rich, continuous, scale-dependent, profile-dependent responses
- a later readout layer may compress those responses into center, direction, class, or symbol
- therefore symbol-level failure does not automatically imply physical-core failure

## What “physical computation” means in this project
Physical computation here does **not** mean “the simulator already contains a neural network in disguise.”
It means:
- a structured physical body is placed in a field / perturbation regime
- its material and geometric organization transform the perturbation into structured internal response
- those responses are sampled by interface bundles and later compressed by a readout
- the body is treated as a computation-bearing dynamical object, not as a passive conduit

Practical consequence:
- response structure matters more than early symbolic correctness
- local pattern generation, propagation, damping, and routing all count as part of the computation

## What “symbol” means in this project
A symbol is a later-stage semantic compression, not a primitive object.
Examples:
- `translation_x_pos`
- `translation_x_neg`
- `rotation_z_pos`
- `baseline`

Important boundary:
- the cell sphere itself does **not** inherently emit these symbols
- an external readout layer emits them
- therefore a symbolic label is only as trustworthy as the readout that produced it

## What the cell sphere is
The cell sphere is not just a container.
The current project treats it as:
- a structured physical computation body
- a relative spatial origin
- a time-and-space lever arm that changes sensitivity to field input as scale changes
- a carrier of shell structure, propagation structure, and response geometry

Implication:
- changing cell count changes more than “resolution”
- it changes response geometry, delay structure, shell ratios, and observability

## What the foam mesh is
The foam mesh is not merely a static support scaffold.
It is currently understood as:
- the structure that stabilizes the sphere
- the coupling fabric that constrains propagation
- part of the mechanism that shapes which responses survive, spread, or cancel

Current caution:
- we still have not proven bottom-layer robustness
- the foam mesh may be correct enough to sustain useful response structure, but not yet proven scale-robust

## What interface bundles are
Interface bundles are not simple wires.
In current project language they are:
- distributed measurement units
- localized coupling / receiving structures
- part of the separation and transmission process
- the source of the event-level observable streams consumed by the external readout

Strong rule:
- interface bundles may measure and transmit
- they should not be treated as final semantic judges

## What the external readout is
The external readout layer is the system that turns continuous response into symbolic categories.
Current role:
- gate translation vs nontranslation
- decide sign within translation
- refine nontranslation classes such as baseline vs rotation

Project reality learned so far:
- the external readout has been the dominant bottleneck through most of Stage 1
- many apparent “physical failures” were actually readout geometry failures

## Core top-level goal
The project does **not** want pointwise equality across scales.
The goal is not:
\[
A_{N_1}=A_{N_2}
\]

The real goal is a constrained semantic equivalence:
\[
A_{N_1}\sim_{\Phi}A_{N_2}
\]
meaning:
- raw states may differ across scales
- but after a controlled overview/readout mapping \(\Phi\), they should land in the same semantic class
- while different semantic classes must remain separable

This equivalence only has meaning if \(\Phi\) is:
1. low-complexity
2. non-probe-informed at the target scale
3. non-collapsing for different semantics

## Why drift is not automatically bad
The project explicitly accepts:
- drift can be useful
- conversion can be useful
- coarse-graining can be useful

But drift must be audited.
Useful drift:
- preserves semantic recoverability
- can be explained by scale, profile, or overview structure
- forms stable effective classes

Bad drift:
- forces arbitrary rescue thresholds
- causes random category crossing
- only works on specific seeds or probe-tuned panels
- collapses different semantics into one class

## Why the project is nontraditional
The project is nontraditional in **system composition**:
- cell sphere + foam mesh + interface bundles + external readout + drift auditing

It is **not** nontraditional in the mathematical tools it may borrow.
Mature imported tool families are allowed when useful:
- observability / delay embedding / effective dimension
- metric-aware gating
- multiscale time-series analysis
- Helmholtz-Hodge / Hodge-Morrey-Friedrichs style field decomposition
- spherical harmonic overview channels
- coarse global integral channels

## Theories and analogies that are allowed but not yet facts
Allowed as inspiration only:
- RG-like coarse-graining analogies
- metric-tensor flow analogies
- Ricci-flow-like drift handling analogies
- thermalization / entropy analogies

Not allowed as current project facts.
They remain hypotheses or metaphors until implemented and validated.

## Current discipline
Do not:
- treat analogies as mechanisms
- treat symbolic failure as direct proof of physical failure
- promote probe-informed emergency fixes to clean mainline solutions
- confuse clean but weak rules with strong and validated rules

Do:
- preserve the matter-first stance
- separate measurement, overview, and decision layers
- demand that the readout justify semantic equivalence across scales


## Governance corollary — success is two-layered
A successful farther-scale result now has two meanings that must stay separated:
- **physical meaning**: the body still produces structured response geometry
- **readout meaning**: a low-complexity separator can still recover semantics from that geometry

The project treats both as important.
But it does **not** allow the second statement to silently replace the first.


## Governance note — separator naming discipline (v29)
Farther-scale rules that intervene after overview-first readout must be named as **separator / safeguard / compensator** rules, not as proofs that the cell sphere directly emits clean symbolic categories. This naming discipline is part of the project’s matter-first boundary: separator success is useful evidence, but it does not erase the distinction between physical-response evidence and readout-compensator evidence.


## Constraint note on Φ
The project still uses the target relation
\[
A_{N_1}\sim_{\Phi}A_{N_2}
\]
but current engineering discipline should be read as follows:
- `\Phi` is always understood under **explicit observational and validation constraints**
- unrestricted all-scale semantic recoverability is **not** assumed to be already established
- current Stage 1 claims are about whether a low-complexity, non-probe-informed mapping can preserve recoverability on the audited panel family and scale regime
- if information appears to leave the current gate basis, that is not immediate proof of physical-core absence; it may instead indicate a projection mismatch or an underbuilt observable/overview layer

Practical reading:
- current negative results should be audited as failures of the **current measurement/overview/decision chain**, not automatically as proof that the physical body contains no recoverable information
- current positive results should be treated as evidence for **controlled recoverability**, not yet as proof of unrestricted universal recoverability


## Update — v36 observation vs basis-miss note
The project now records an additional discipline point for farther-scale residuals:
- observation failure under the current gate basis does **not** automatically imply information absence in the physical body
- a residual may reflect a current readout / projection mismatch rather than a proof that the underlying response no longer exists
- therefore farther-scale residual audits should distinguish `SNR loss` from `basis / projection miss` whenever possible

This note does **not** upgrade any particular basis-miss interpretation into a project fact. It simply preserves the discipline that measurement failure, overview failure, and physical-core failure are different claims and must be audited separately.

## v55 continuity note
Controlled-stack success and controlled-stack boundary are both readout-side findings first. The appearance of ATLAS-R7 and ATLAS-R8 at N288 phase 2 does not by itself justify a route change away from overview-first or toward physical-core rewrite.


## v58 note
A panel that clears only by replay on frozen analysis rows still counts as **candidate evidence**, not verified closure.
The project must continue to distinguish between:
- structured response still being present
- a readout-side bridge being candidate-defined
- a bridge being verified by raw-panel rerun

## v59 grounding-project and meta-Φ note
Stage 1 should now be read explicitly as a **grounding / anchoring project** inside a larger research program.
Its job is to earn the right to talk about richer structures by first showing that a simple audited mapping can preserve recoverability on controlled panels.

Practical consequence for `\Phi`:
- the **mainline** still requires a single explicitly bounded low-complexity `\Phi` for each promotable claim
- a family `{\Phi_i}` indexed by viewpoint, time window, observable subset, or scale-normalization choice may be studied only as an **appendicial relation object**
- such a `\Phi`-family study is acceptable when it asks whether multiple auditable low-complexity views are related projections of a deeper observability geometry
- it is **not** acceptable to use an uncontrolled ensemble of `\Phi_i` to hide mainline complexity or rescue target panels silently

So the project may study a higher-order relation among `\Phi` mappings, but that higher-order object remains a hypothesis about observability structure until it is itself constrained, auditable, and non-collapsing.


## v60 note — clean farther-scale replay does not license a Stage-2 leap
The full `N288 harder` target family now clears under a consolidated fresh raw replay of the fixed v59 stack.
This strengthens Stage 1 as a **grounding / anchoring success under controlled audit conditions**.
It does **not** change the basic discipline:
- controlled recoverability is still not unrestricted closure
- a clean farther-scale replay is still not proof that compensation is unnecessary
- the next serious question is still whether the promoted measurement / overview chain is provenance-clean

Practical consequence:
- a family of `\Phi` views remains acceptable as an **appendicial relation object**
- but the promotable mainline still needs one explicitly governed `\Phi_main` with auditable provenance
- therefore Stage-1.5 provenance work now takes priority over importing heavier Stage-2 mechanism language


## v61 note — provenance-clean Phi_main now becomes explicit
The project now distinguishes more sharply between two different things:
- a **controlled farther-scale benchmark** that can still be useful even if some of its core observables are readout-derived
- a **promotable Phi_main** that must be built only from acceptable pre-decision observables

Practical rule:
- `raw` and `process-derived` inputs may be admissible for a clean `Phi_main` if they remain low-complexity and auditable
- `readout-derived` inputs may still support benchmark interpretation or appendix-level diagnostics
- but a readout-derived core gate/sign/separator basis must **not** be narrated as proof that a clean pre-decision semantic mapping has already been earned

So after v61 the project keeps the farther-scale benchmark, but it no longer treats the current core overview basis as promotable `Phi_main` evidence.
## v62 grounding note
v62 establishes a new distinction inside Stage 1:
- the frozen v59 stack remains a **historical controlled recoverability benchmark**
- the new v62 candidate is the first compact `Phi_main` candidate that is built from provenance-clean process-derived coordinates only and still replays the frozen full `N288 harder` family cleanly

This sharpens the meaning of Stage 1 as a grounding / anchoring phase.
The project now has stronger evidence that semantic recoverability can be written in pre-decision process coordinates without rewriting the substrate first.
That does **not** end the matter-first stance.
It strengthens it.

Practical consequence:
- entering Stage 2 does **not** require immediate bottom-layer reconstruction
- the frozen Stage-1 substrate should be kept as a comparator while the v62 candidate is stress-tested beyond the frozen benchmark
- any Stage-2 substrate branch should start as a parallel branch, not as a silent replacement for the now-cleaner Stage-1 observability route
## v63 note — farther unseen-scale clean result strengthens the frozen Stage-1 comparator
The frozen v62 process-only `Phi_main` candidate now remains clean on a fresh `N384 harder` panel with seeds `[7, 8, 9, 10, 11, 12, 13, 14]`.
This matters philosophically because it sharpens what Stage 1 has actually earned:
- a clean process-derived semantic mapping is no longer only a frozen-benchmark object
- the current substrate remains a credible comparator substrate rather than an immediately disposable provisional toy
- entering Stage 2 still does **not** require first narrating the present substrate as physically exhausted

## v63 note — `k` should be treated as a controlled re-metrization / canonicalization index, not as a novelty claim
If the project keeps the `k` language, the current evidence supports a narrower and more precise meaning.
`k` should **not** be sold as “there exists a scale index” in the generic sense; that is old.
The more project-specific reading is:
- `k` indexes an admissible way of **cropping**, **coarse-graining**, and **re-metrizing** response space so that placeholder-tracking structure can be isolated from irrelevant spacetime clutter
- a `k`-move may merge dispersed response fragments into a tighter effective observability object only if the move remains auditable and non-collapsing
- in that reading, `k` is closer to a controlled canonicalization operator on response families than to a mere resolution label

Important boundary:
- this is still an **appendicial hypothesis language**, not a promoted mechanism
- until a `k`-indexed transformation is explicitly implemented and audited, the mainline should keep using the simpler `Phi_main` / overview / residual language

## v63 note — interface bundles should be re-described, not discarded
The original project stance correctly refused to treat interface bundles as simple wires.
But after the provenance work and the clean process-only candidate, the current best wording is more precise:
- interface bundles are part of the **physical information unit**
- but they are best described as **boundary-layer measurement / coupling / observability structures**
- they are neither the same thing as the cell-sphere / foam-mesh computation-bearing body nor merely an external readout
- they should remain below the overview / decision layer and should not be narrated as final semantic judges

This change is a refinement of ontology, not a demotion of importance.
It preserves the matter-first stance while keeping measurement, overview, and decision more cleanly separated.


## v64-v65 clarification — `k` and interface bundles after the clean process-only line
The project now treats `k` more sharply as an appendix-level **controlled canonicalization / re-metrization index** on placeholder-tracking response families.
That means:
- `k` is not being claimed as a novelty concept
- `k` does not by itself imply Wilsonian RG, metric flow, or any other imported mechanism
- `k` names an admissible way of pruning and re-metrizing response space so that relevant placeholder-tracking structure becomes a tighter effective observability object without collapsing semantics

The project also now uses more precise ontology for interface bundles:
- they remain part of the physical information unit
- but they are best described as **boundary-layer measurement / coupling / observability structures**
- they are neither mere passive wires nor the final semantic judges

## v65 note — grammar-shift evidence matters more than rhetoric inflation
The frozen v62 process-only candidate is now clean on two distinct farther-scale panel families at `N384`:
- the carried-forward harder family from v63
- the grammar-shift scout family from v65 (`early_sharp / mid_balanced / late_soft`, seeds [15, 16, 17, 18])

This slightly strengthens a narrow claim only:
- the current Stage-1 substrate still carries semantically recoverable structure in provenance-clean coordinates
It does **not** justify upgrading appendix analogies into mechanisms.

## v66 note — full grammar-shift seed expansion still supports the clean process-only reading
The frozen v62 `Phi_main` has now stayed clean on the completed `N384` grammar-shift family with profiles `early_sharp / mid_balanced / late_soft` across seeds `15-22`.

Practical reading:
- the project is no longer relying only on one farther benchmark family
- a process-derived coordinate system can survive both scale extension and a bounded grammar change
- Stage-2 substrate replacement is still **not** forced by current evidence



## v67 note — bounded grammar-family transfer
The frozen v62 process-only candidate has now remained clean on a second farther unseen grammar family at `N384` (`early_balanced / mid_soft / late_sharp`) in a bounded scout. This slightly strengthens the view that the current clean coordinate system is not tied only to one nuisance grammar. It does **not** upgrade grammar-family transfer into mechanism or all-scale closure.


## v68 note — when appendix-level `Phi`-family / `k`-canonicalization diagnostics become justified
Appendix-level `Phi`-family / `k`-canonicalization diagnostics are now justified **only as a governed parallel branch**, not as a mainline replacement.

Why now:
- the promoted `Phi_main` has already been cleaned to a raw/process-only candidate
- bounded farther-scale replay remains clean across multiple unseen grammar families at `N384`
- no new residual family is currently forcing a physical-core rewrite

What this means:
- `Phi`-family studies may now ask whether alternate controlled normalizations or `k`-indexed remetrizations reveal stronger relation structure
- but any such study must stay appendicial until it proves low complexity, non-collapsing behavior, and non-probe-informed selection at the target scale
- the frozen Stage-1 mainline remains the comparator and cannot be silently replaced by a richer appendix mapping
