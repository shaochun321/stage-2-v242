# BASELINE LOCAL BASIN SMOOTHNESS MATHEMATICAL NOTE STAGE1 V113

Let `h = 0.02` and define sampled depth values `d(x_i)` on

`x_i in {0.22,0.24,0.26,0.28,0.30,0.32}`.

The sampled sequence is

`[d(0.22), d(0.24), d(0.26), d(0.28), d(0.30), d(0.32)] = [0.33, 0.67, 1.0, 1.0, 0.67, 0.33]`.

Define the discrete first slope on each interval by

`D_h d([x_i, x_(i+1)]) = (d(x_(i+1)) - d(x_i)) / h`.

Then the sampled interval slopes are:

- `[0.22,0.24]`: `17.0`
- `[0.24,0.26]`: `16.5`
- `[0.26,0.28]`: `0.0`
- `[0.28,0.30]`: `-16.5`
- `[0.30,0.32]`: `-17.0`

Therefore a continuous piecewise-affine interpolant exists that matches all sampled values exactly.

However, C1 smoothness is not supported, because derivative jumps occur at the core edges:

- `x=0.26`: left derivative `16.5`, right derivative `0.0`, jump `-16.5`
- `x=0.28`: left derivative `0.0`, right derivative `-16.5`, jump `-16.5`

A single symmetric quadratic least-squares fit yields max sample error `0.068571`, which is too large to treat the sampled basin as a single smooth bowl.
