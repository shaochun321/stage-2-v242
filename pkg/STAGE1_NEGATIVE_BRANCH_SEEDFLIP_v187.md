# STAGE1 NEGATIVE BRANCH SEEDFLIP v187

## What this version does
v187 narrows the v186 downstream hardening split to the **negative rotation branch** only.
It does not re-open the global floating-vs-ground question.
It asks one concrete question:

> Under the current best direct-driver cut (`vestibular_rotation_tangential_gain_cut`),
> why does `rotation_z_neg` stop looking like a single hardening object and instead split by seed?

## Source
Built directly from the multiseed controlled split report:
- `outputs/stage1_controlled_split_multiseed_v184/stage1_controlled_split_multiseed_report_v184.json`

## Core result
For `rotation_z_neg` under `vestibular_rotation_tangential_gain_cut`:
- `seed7` remains **interface_first**
- `seed8` flips to **readout_first**

This is a genuine **failure-layer flip**, not just a scalar strength change.

## Readout internal anatomy
The dominant readout subcomponent for both seeds is:
- `classification_margin`

But the surrounding state differs:

### seed7
- readout active counts fall toward `translation`
- active interface mode collapses to `static_like`
- interpretation: readout is damaged, but interface transport failure is still larger

### seed8
- readout active counts remain `rotation`
- active interface mode stays `rotation_like`
- interpretation: interface is not the first visible crack; the first visible crack is already in readout-level shell virtualization / classification margin

## Engineering verdict
This is **not yet** a reason to rewrite the bottom cell-sphere structure first.
The current evidence localizes the most actionable instability to the **negative branch downstream organization**, especially the readout-side hardening path.

So the next move should be:
- harden the negative-branch readout path,
- decompose shell virtualization into subterms,
- only revisit bottom-structure rewrite if that downstream hardening fails to stabilize the branch.

## Recommended next step
`v188` should perform a **negative-branch readout anatomy split**:
- `channelization`
- `classification_margin`
- shell role / virtualization handling

The goal is to find which of these is the first unstable readout carrier in `seed8`.
