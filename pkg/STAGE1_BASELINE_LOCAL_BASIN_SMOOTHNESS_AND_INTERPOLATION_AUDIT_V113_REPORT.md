# STAGE1 BASELINE LOCAL BASIN SMOOTHNESS AND INTERPOLATION AUDIT V113 REPORT

## Status

- Mainline reference remains frozen at v62 raw/process-only candidate.
- Runtime continuation line remains baseline-only local-basin refinement.
- Stage 2 remains closed.

## This round

This round audits whether the sampled local basin identified in v110-v112 is better modeled as a smooth bowl or as a piecewise-affine C0 object.

## Main result

The sampled accepted band `[0.22, 0.32]` supports an exact C0 piecewise-affine interpolant, but does not support C1 smoothness at the core edges.

Key evidence:

- derivative jump at `x=0.26`: `+16.5 -> 0.0`
- derivative jump at `x=0.28`: `0.0 -> -16.5`
- single symmetric quadratic fit max sample error: `0.068571`

## Reading

The best sampled description is not a featureless flat strip and not a single smooth parabola. It is a short flat floor joined to piecewise-affine shoulders.

## Default next step

Run v114 baseline-only off-grid midpoint probing audit while keeping the v113 smoothness and interpolation profile frozen as reference.
