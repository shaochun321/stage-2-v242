# Reader Baseline-Only Runtime Adjustment Spec Stage1 v101

v101 defines one bounded adjustment emulator for baseline only.

## Branch intent
Turn the old single cover window into a stable two-window cover region without creating new semantic miss.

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
