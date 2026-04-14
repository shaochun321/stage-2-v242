# STAGE1 BASELINE SUPPORT-EXIT EDGE SHRINK AUDIT V108 REPORT

## Status
- Stage 2: closed
- Scope: baseline-only
- Objective: shrink support-exit at the two edges of the accepted v107 band without reintroducing semantic miss
- Result type: edge densification without outward widening

## Reference
- v107 accepted band: 0.22 through 0.32
- v106 dense centerline at 0.28: phi_cover 0.6, semantic_error 0.0, support_exit 0.4, stable_windows 3

## Main result
v108 does **not** widen the accepted band beyond v107. The accepted interval remains **0.22 through 0.32**. However, both accepted edge points become denser:

- Left edge 0.22: support-exit 0.6 -> 0.4, phi-cover 0.4 -> 0.6, stable windows 2 -> 3
- Right edge 0.32: support-exit 0.6 -> 0.4, phi-cover 0.4 -> 0.6, stable windows 2 -> 3
- Semantic miss stays at 0.0 inside the full accepted band

Outer cliffs remain in place:
- 0.20 fails with partial rescue only
- 0.34 fails with partial rescue only

## Cold reading
The baseline branch is now better supported at the **edges** of its accepted band. This means the local structure is becoming less brittle, but it is still not broad enough to count as a larger-scale recovery. Support coverage remains the next bottleneck.

## Next default step
Run **v109 baseline-only outer-cliff probing audit** while keeping the v108 edge-shrunk accepted band frozen as reference.
