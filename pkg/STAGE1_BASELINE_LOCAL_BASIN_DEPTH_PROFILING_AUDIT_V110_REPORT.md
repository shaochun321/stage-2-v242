# STAGE1 BASELINE LOCAL BASIN DEPTH PROFILING AUDIT V110

## Status
local_basin_profile_confirms_short_flat_core_and_shallow_shoulders

## What this round asked
V109 established that the accepted baseline band is a local basin with steep outer cliffs. V110 asks a narrower question: inside that basin, is the structure flat, point-like, or internally graded?

## Main result
The accepted band remains frozen at `0.22 -> 0.32`, but it is **not** featureless. It profiles into:

- lip edges: `0.22`, `0.32`
- inner shoulders: `0.24`, `0.30`
- short flat core floor: `0.26`, `0.28`

All six accepted points remain semantic-clean (`semantic_miss = 0.0`), with the same support-exit budget (`0.4`) and three stable windows. What changes is the **depth margin** to the first-failure boundary.

## Depth profile
| shift | first-failure margin | full-cliff margin | normalized depth | zone |
|---|---:|---:|---:|---|
| 0.22 | 0.02 | 0.04 | 0.33 | lip_edge |
| 0.24 | 0.04 | 0.06 | 0.67 | inner_shoulder |
| 0.26 | 0.06 | 0.08 | 1.00 | flat_core_floor |
| 0.28 | 0.06 | 0.08 | 1.00 | flat_core_floor |
| 0.30 | 0.04 | 0.06 | 0.67 | inner_shoulder |
| 0.32 | 0.02 | 0.04 | 0.33 | lip_edge |

## Reading
V110 changes the project status in one specific way: the local accepted basin now reads less like a single miraculous point and more like a **small neighborhood-valued information origin** under the current chart. It is still small, still locally bounded, and still not a global plateau.

## Default next step
Run v111 baseline-only local-basin asymmetry audit while keeping the v110 depth profile frozen as reference.
