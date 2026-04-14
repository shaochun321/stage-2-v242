# STAGE1 BASELINE LOCAL BASIN ASYMMETRY AUDIT V111 REPORT

`v111` audits left-right asymmetry of the local baseline basin found in `v109` and profiled in `v110`.

## Mathematical setup

Let `x` be the competition-shift coordinate, and define

- `phi(x)` = `phi_cover_ratio`
- `e(x)` = `semantic_error_ratio`
- `s(x)` = `support_exit_ratio`
- `w(x)` = `stable_cover_windows`

The sampled accepted set remains

`A = { x : phi(x) > 0, e(x)=0, w(x) >= 2 }`

with accepted interval `[0.22, 0.32]` and sampled center `c = 0.27`.

For mirrored pairs `(c-d, c+d)`, define

- `A_phi(d)=|phi(c-d)-phi(c+d)|`
- `A_e(d)=|e(c-d)-e(c+d)|`
- `A_s(d)=|s(c-d)-s(c+d)|`
- `A_w(d)=|w(c-d)-w(c+d)|`

and aggregate

`A(d)=A_phi(d)+A_e(d)+A_s(d)+0.25*A_w(d)`.

## Measured result

Inner mirrored pairs:

- `(0.22, 0.32)`, `d=0.05`, `A(d)=0`
- `(0.24, 0.30)`, `d=0.03`, `A(d)=0`
- `(0.26, 0.28)`, `d=0.01`, `A(d)=0`

Outer reference mirrored pairs:

- `(0.20, 0.34)`, `d=0.07`, `A(d)=0`
- `(0.18, 0.36)`, `d=0.09`, `A(d)=0`

Therefore the current sampled basin is mirror-symmetric about `c = 0.27`.

## Interpretation

The baseline recovery structure is not a one-sided strip. Under the current chart, it is a symmetric local basin with

- lip pair: `(0.22, 0.32)`
- shoulder pair: `(0.24, 0.30)`
- flat-core pair: `(0.26, 0.28)`

## Boundary

This remains appendix-only and baseline-only. It sharpens the geometry of the current local basin and does not establish a global origin.

## Next default step

Run `v112` baseline-only local-basin curvature audit while keeping the `v111` symmetry profile frozen as reference.
