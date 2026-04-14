
# STAGE1 BASELINE LOCAL BASIN CURVATURE AUDIT V112 REPORT

## Status
sampled_local_basin_shows_piecewise_linear_shoulders_and_concentrated_negative_curvature_at_core_edges

## What this round did
This round froze the v111 symmetric local basin and measured its sampled curvature on the accepted lattice. The goal was to translate the informal basin shape language into discrete mathematical statements.

## Frozen reference
- accepted band: 0.22 to 0.32
- sampled center: 0.27
- accepted grid: 0.22, 0.24, 0.26, 0.28, 0.30, 0.32

## Depth profile
- depth scores: [0.33, 0.67, 1.0, 1.0, 0.67, 0.33]
- first-failure margins: [0.02, 0.04, 0.06, 0.06, 0.04, 0.02]

## First differences
- interval 0.22->0.24: depth slope = 17.0, margin slope = 1.0
- interval 0.24->0.26: depth slope = 16.5, margin slope = 1.0
- interval 0.26->0.28: depth slope = 0.0, margin slope = 0.0
- interval 0.28->0.30: depth slope = -16.5, margin slope = -1.0
- interval 0.30->0.32: depth slope = -17.0, margin slope = -1.0

## Second differences
- at x=0.24: depth second difference = -0.01, margin second difference = -0.0, zone = core_transition
- at x=0.26: depth second difference = -0.33, margin second difference = -0.02, zone = core_transition
- at x=0.28: depth second difference = -0.33, margin second difference = -0.02, zone = core_transition
- at x=0.30: depth second difference = -0.01, margin second difference = 0.0, zone = core_transition


## Reading
- The shoulders are sampled-linear: zero second difference at 0.24 and 0.30.
- The flat floor is not infinitely wide: negative second difference is concentrated at 0.26 and 0.28.
- Therefore the local basin is not a single-point spike and not a smooth parabola.
- The best sampled description is: short flat floor + piecewise-linear shoulders + concentrated core-edge curvature.

## Governing interpretation
This is still a chart-local, interface-conditioned result. It is a geometric property of the currently recovered baseline neighborhood, not a claim about a unique global or physical origin.

## Next default step
Run v113 baseline-only local-basin smoothness and interpolation audit while keeping the v112 curvature profile frozen.
