# V200 substrate trace and interface-bundle discrete strata note

## Intent
V200 adds a `T_k` axis below `O_k / P_k / R_k`.

The goal is to treat recursive transfer as a spacetime correspondence problem rather than as a closed loop.
The physical substrate is assumed to retain more information than the current system can directly read.
The current system samples that hidden record through interface-bundle discrete strata.

## Working interface-bundle strata
V200 operationalizes three interface-bundle discrete strata:

1. `measurement`
   - captures deformation / force / radial motion facing the boundary
2. `coupling`
   - captures transport agreement across interface flux / carrier density / anchor potential
3. `observability`
   - captures the partial readable face that later feeds process/readout semantics

These are not treated as final semantics.
They are treated as the earliest discrete sampling face of a deeper substrate trace.

## Recursive principle
`T_k -> O_k -> P_k -> R_k`, with forward transfer into later slices.
There is no closure claim.
Residual pressure may reappear as later substrate or origin-side state.

## Parallel residual additions
V200 adds:
- `R006 temporal_trace_aliasing`
- `R007 interface_measurement_dropout`

These are intended to keep small substrate-facing losses visible without reopening Stage-1 as a crisis.
