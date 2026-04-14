
# BASELINE LOCAL BASIN CURVATURE EXPLANATION STAGE1 V112

## Plain mathematical reading
Let the sampled accepted shifts be

S = {0.22, 0.24, 0.26, 0.28, 0.30, 0.32}.

Define a sampled depth function d(x) by the normalized depth score:

- d(0.22)=1/3
- d(0.24)=2/3
- d(0.26)=1
- d(0.28)=1
- d(0.30)=2/3
- d(0.32)=1/3

With lattice step h=0.02, define the discrete first difference

Delta d(x_i) = (d(x_{i+1}) - d(x_i)) / h

and the discrete second difference

Delta^2 d(x_i) = d(x_{i+1}) - 2 d(x_i) + d(x_{i-1}).

Then the sampled second differences are:

- Delta^2 d(0.24) = 0
- Delta^2 d(0.26) = -1/3
- Delta^2 d(0.28) = -1/3
- Delta^2 d(0.30) = 0

## Meaning
- Zero second difference on the shoulders means the sampled shoulders are locally linear.
- Negative second difference at 0.26 and 0.28 means the profile bends downward there.
- So the accepted region is not best described as a single sharp point, and also not as a smooth parabola over the whole band.
- The sampled shape is better described as a short flat floor attached to piecewise-linear shoulders.
