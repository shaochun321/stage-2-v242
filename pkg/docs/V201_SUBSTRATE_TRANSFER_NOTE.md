# V201 substrate transfer note

V201 does not introduce a new formal layer above `T_k` yet.
Instead, it makes the cross-slice substrate transfer explicit so a later layer can be built on real accounting rather than narrative.

## What is added

- `T_k` still represents hidden substrate spacetime traces sampled through interface-bundle discrete strata.
- A new transfer registry describes strict adjacent-slice transfer rules.
- Runtime output now includes `substrate_transition_trace` with:
  - information retention ratio
  - information leakage ratio
  - latent remainder ratio
  - conserved / dissipated / reintroduced information mass
  - channel-wise correspondence for measurement / coupling / observability

## Why this matters

This keeps the system recursive without forcing a closed loop.
Residual pressure can still reappear in later slices, but the path is now described with transfer accounting.
