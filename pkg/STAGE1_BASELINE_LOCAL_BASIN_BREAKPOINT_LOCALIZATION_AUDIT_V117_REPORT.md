# Stage1 Baseline Local Basin Breakpoint Localization Audit v117

## Status

- Stage 2: closed
- Parent line: v116 quarter-step local-basin probing
- Focus: local breakpoint localization under baseline-only basin geometry

## Core result

The current baseline local basin is modeled best as a symmetric piecewise-affine object with exactly two breakpoints at x = 0.26 and x = 0.28. The flat core spans [0.26, 0.28].

## Mathematical reading

Let d(x) denote the normalized local basin depth. Then the currently supported object is:

- left shoulder: d(x)=1/3+(50/3)(x-0.22), x in [0.22,0.26]
- flat core: d(x)=1, x in [0.26,0.28]
- right shoulder: d(x)=1-(50/3)(x-0.28), x in [0.28,0.32]

This is not a single smooth bowl. It is a symmetric piecewise-affine basin with two breakpoint interfaces and one short plateau.

## Authoritative reading

The current baseline local basin is best read as a symmetric piecewise-affine object with exactly two breakpoints at x=0.26 and x=0.28, enclosing a short flat core on [0.26,0.28] rather than a single smooth bowl.
