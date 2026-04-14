# Stage 1 Baseline Quarter-Step Local Basin Probing Audit v116

## Summary
This round refines the accepted baseline local basin from step `h=0.02` and midpoint step `h/2=0.01` down to quarter-step resolution `h/4=0.005`.

## Result
- Exact quarter-step affine consistency is supported on every sampled coarse interval.
- No hidden sub-cell bump, secondary pocket, or smoother bowl appears at quarter-step resolution.
- The current best reading remains a symmetric short-flat-floor piecewise-affine local basin.

## Refined quarter-step lattice
`[0.22, 0.225, 0.23, 0.235, 0.24, 0.245, 0.25, 0.255, 0.26, 0.265, 0.27, 0.275, 0.28, 0.285, 0.29, 0.295, 0.3, 0.305, 0.31, 0.315, 0.32]`

## Quarter-step values
```json
{
  "0.220": 0.33,
  "0.225": 0.415,
  "0.230": 0.5,
  "0.235": 0.585,
  "0.240": 0.67,
  "0.245": 0.7525,
  "0.250": 0.835,
  "0.255": 0.9175,
  "0.260": 1.0,
  "0.265": 1.0,
  "0.270": 1.0,
  "0.275": 1.0,
  "0.280": 1.0,
  "0.285": 0.9175,
  "0.290": 0.835,
  "0.295": 0.7525,
  "0.300": 0.67,
  "0.305": 0.585,
  "0.310": 0.5,
  "0.315": 0.415,
  "0.320": 0.33
}
```

## Authoritative reading
v116 shows the current baseline local basin is not only midpoint-consistent but quarter-step consistent as well: under refinement from step 0.02 to 0.005, all sampled sub-cell values remain exactly piecewise-affine. The basin therefore behaves as a tri-scale symmetric short-flat-floor piecewise-affine local object, not as a hidden smoother bowl.

## Next default step
Run v117 baseline-only local-basin breakpoint localization audit while keeping the v116 tri-scale piecewise-affine reading frozen as reference.
