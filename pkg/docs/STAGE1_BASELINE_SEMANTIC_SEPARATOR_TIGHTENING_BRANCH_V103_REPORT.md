# Stage1 Baseline Semantic Separator Tightening Branch v103 Report

## Current status
- authoritative mainline: `v62 raw/process-only candidate`
- current continuation branch: `v103 baseline semantic separator tightening branch`
- Stage 2: closed

## What changed in v103
- v103 keeps the object narrow and stays baseline-only
- it does not claim global repair; it only tests whether separator tightening can reduce baseline semantic miss under the hard wall
- the mild set stays accepted at `4 / 4`
- the hard wall is partially rescued but still not accepted

## Quantitative summary
- mild scenarios accepted: 4 / 4
- mild minimum stable cover windows: 2
- hard wall phi cover ratio: 0.2
- hard wall semantic error ratio: 0.2
- hard wall support exit ratio: 0.6
- hard wall stable cover windows: 1
- hard wall accepted: False
- status: `partial_hard_wall_rescue_without_full_stability`

## Why this round matters
It answers a narrower question than v102.
The question is not whether the baseline windows exist. v102 already showed that they do.
The question here is whether a baseline-only semantic separator adjustment can do anything useful at the hard wall.
The answer is yes, but only partially.
It cuts semantic miss in half and opens one fragile cover window.
That is progress, but it is still not enough to narrate baseline as solved.

## Default next step
Do one baseline-only competition-gate decoupling micro-branch.
Keep Stage 2 closed and keep rotation out of the active object set.
