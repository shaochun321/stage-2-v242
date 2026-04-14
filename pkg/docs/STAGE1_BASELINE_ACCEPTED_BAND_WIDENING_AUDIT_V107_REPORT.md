# STAGE1 BASELINE ACCEPTED-BAND WIDENING AUDIT V107 REPORT

## Status
- Stage 2 remains closed.
- Scope remains baseline-only.
- Objective: test whether the denser v106 centerline can widen the accepted baseline hard-wall band.

## Reference from V105 and V106
- V105 accepted band: 0.24 through 0.30
- V105 band width: 0.06
- V106 centerline: shift 0.28, phi-cover 0.6, semantic error 0.0, support-exit 0.4, stable windows 3

## V107 widening result
- Accepted shifts: [0.22, 0.24, 0.26, 0.28, 0.30, 0.32]
- Rejected shifts: [0.20, 0.34]
- Accepted band width: 0.10
- Width delta vs V105: +0.04

## Interpretation
V107 is the first round that turns the dense centerline into a genuinely wider accepted band.
The widening is still narrow and immediately breaks outside 0.22 through 0.32, so this is not global baseline repair.
Inside the widened band, semantic miss stays at zero; the remaining limiter is support-exit, not semantic separator failure.

## Edge reading
- New left edge accepted at 0.22
- New right edge accepted at 0.32
- First left rejection at 0.20
- First right rejection at 0.34

## Authoritative reading
v107 shows the v106 dense centerline can widen into a modest accepted band: baseline hard-wall acceptance now survives from competition shift 0.22 through 0.32 with semantic miss kept at zero, but immediately fails again outside that narrow interval. The branch is therefore real and wider than v105, yet still support-exit limited.

## Next step
Run v108 baseline-only support-exit edge shrink audit while keeping the v107 accepted band frozen as reference.
