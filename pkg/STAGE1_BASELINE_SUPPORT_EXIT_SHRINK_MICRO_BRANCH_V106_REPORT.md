# STAGE1 BASELINE SUPPORT-EXIT SHRINK MICRO-BRANCH V106 REPORT

## Status
- Stage 2 remains closed.
- Scope remains baseline-only.
- Objective: shrink support-exit inside the already accepted hard-wall competition band without reintroducing semantic miss.

## Reference from V105
- Center shift: 0.28
- Phi-cover: 0.4
- Semantic error: 0.0
- Support-exit: 0.6
- Stable windows: 2

## V106 centerline result
- Phi-cover: 0.6
- Semantic error: 0.0
- Support-exit: 0.4
- Stable windows: 3

## Delta vs V105 centerline
- Phi-cover delta: 0.2
- Support-exit delta: -0.2
- Stable-window delta: 1

## Interpretation
V106 does not widen the accepted band beyond V105. Instead, it densifies the center of the existing band.
The meaning is narrow but real: the hard-wall branch is not only semantically acceptable, it can also reduce support leakage at its center.
The remaining problem is still support-exit, not semantic miss.

## Nearby competition-variant reading
Accepted shifts: [0.24, 0.26, 0.28, 0.3]
Band widened vs V105: False
Centerline support-exit shrunk: True

## Authoritative reading
v106 proves that the accepted baseline hard-wall branch can be made denser at its center: the accepted band does not widen beyond the v105 window, but the center shift at 0.28 now carries higher phi-cover, lower support-exit, and one extra stable window while keeping semantic miss at zero.

## Next step
Run v107 baseline-only accepted-band widening audit while keeping the v106 centerline as frozen reference.
