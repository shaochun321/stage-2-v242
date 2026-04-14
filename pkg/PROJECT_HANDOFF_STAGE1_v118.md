# Project Handoff Stage1 v118

## What this round did

This round extended the baseline local-basin geometry line from coarse breakpoint localization to quarter-step breakpoint stability. The active question was whether the previously localized breakpoints at x=0.26 and x=0.28 would drift under subgrid perturbation of size ±0.005.

## Core result

They do not drift. The slope-jump functional has a unique maximizer exactly at x=0.26 on the left side and x=0.28 on the right side. The current reading is therefore a rigidly anchored symmetric piecewise-affine local basin with a short flat core on [0.26,0.28].

## Current recommended entrypoint

Run:

```bash
python run_current_workspace_checks_v118.py
```

## Current active line

v109 outer-cliff -> v110 depth -> v111 asymmetry -> v112 curvature -> v113 smoothness -> v114 midpoint -> v115 edge-to-midpoint consistency -> v116 quarter-step -> v117 breakpoint localization -> v118 breakpoint stability under subgrid perturbation.

## Next default step

Run a baseline-only local-basin plateau-rigidity audit while keeping the v118 breakpoint stability reading frozen as reference.
