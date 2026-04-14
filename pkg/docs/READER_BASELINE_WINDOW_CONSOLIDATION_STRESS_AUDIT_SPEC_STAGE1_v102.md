# Reader Baseline Window Consolidation Stress Audit Spec Stage1 v102

v102 defines one bounded stress audit for baseline only.

## Audit intent
Check whether the two-window baseline cover region from v101 survives bounded anchor, competition, and temporal pressure.

## Allowed internal mechanisms
- support buffering
- semantic buffering
- temporal buffering
- anchor stabilization
- competition gating

## Forbidden additions
- target label reward
- external evaluator reward
- opaque rescue bonus
- hindsight label leakage
