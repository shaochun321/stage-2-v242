
# BASELINE LOCAL BASIN CURVATURE MATHEMATICAL NOTE STAGE1 V112

Let x be the competition-shift coordinate and let the accepted lattice be

A_cap_grid = {0.22, 0.24, 0.26, 0.28, 0.30, 0.32}.

Define depth d : A_cap_grid -> [0,1] by sampled normalized depth score.

The basin center is c = 0.27 and the lattice spacing is h = 0.02.

## Discrete operators
For consecutive sampled points x_i, define

Delta d(x_i) = (d(x_{i+1}) - d(x_i))/h

and for interior points

Delta^2 d(x_i) = d(x_{i+1}) - 2d(x_i) + d(x_{i-1}).

## Sampled values
Depth sequence:

[d(0.22), d(0.24), d(0.26), d(0.28), d(0.30), d(0.32)]
= [1/3, 2/3, 1, 1, 2/3, 1/3].

Hence:

- Delta d = [16.5, 16.5, 0, -16.5, -16.5]
- Delta^2 d(0.24) = 0
- Delta^2 d(0.26) = -1/3
- Delta^2 d(0.28) = -1/3
- Delta^2 d(0.30) = 0

## Conclusion
The sampled geometry is piecewise rather than globally smooth:

1. linear shoulders on [0.22,0.26] and [0.28,0.32] in sampled form,
2. a short flat floor on [0.26,0.28],
3. curvature concentrated at the floor-edge transitions.
