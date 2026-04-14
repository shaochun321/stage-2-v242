# BASELINE LOCAL BASIN GEOMETRY MATHEMATICAL NOTE STAGE1 V111

## Coordinate and fields
Use the sampled competition coordinate `x`.

- `phi(x)` = `phi_cover_ratio`
- `e(x)` = `semantic_error_ratio`
- `s(x)` = `support_exit_ratio`
- `w(x)` = `stable_cover_windows`

A sampled point is accepted when `phi(x) > 0`, `e(x)=0`, and `w(x) >= 2`.

## Width and center
The accepted interval is `[0.22,0.32]`, so

`W = 0.32 - 0.22 = 0.10`, `c = (0.22+0.32)/2 = 0.27`.

## Translating old metaphors into formulas

- “厚” means accepted width `W` or, locally, multiple neighboring sampled points with the same accepted tuple.
- “尖” means the accepted region contracts to a very small set, often one point or one pair.
- “悬崖” means a large discrete slope when leaving the accepted set. For a sampled step `h`, define `D_h m(x) = (m(x+h)-m(x))/h`. Large `|D_h phi|` or `|D_h e|` at the edge means a cliff.

Example: from `0.22` to `0.20`, `phi` drops from `0.6` to `0.2`, so the sampled slope magnitude is large.

## Symmetry
For mirrored pair `(c-d,c+d)`, define

`A_phi(d)=|phi(c-d)-phi(c+d)|`,
`A_e(d)=|e(c-d)-e(c+d)|`,
`A_s(d)=|s(c-d)-s(c+d)|`,
`A_w(d)=|w(c-d)-w(c+d)|`.

Aggregate:

`A(d)=A_phi(d)+A_e(d)+A_s(d)+0.25*A_w(d)`.

Measured in v111:

- `d=0.05`: `A(d)=0`
- `d=0.03`: `A(d)=0`
- `d=0.01`: `A(d)=0`
- outer reference `d=0.07,0.09`: also `A(d)=0`

So the sampled basin is mirror-symmetric about `c=0.27`.

## Compact reading
The current information-origin proxy is best modeled as a symmetric local basin in the chart coordinate `x`, not as a unique point and not as a global region.
