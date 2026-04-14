# Stage-1 Primitive Mapping Profile v169

This profile estimates how sensor-side body-native primitives flow into process-side primitives.

## What v169 is
- still mainline-side, not an audit extension
- a primitive-to-primitive mapping estimate
- a bridge between body-native subcomponents and process primitives

## Main summary
- cases_total: 5
- statement: v169 estimates a primitive-to-primitive mapping by averaging normalized active-vs-baseline deltas from sensor primitives into process primitives

## Strongest sensor -> process links
- tangential_motion -> mode_contrast (weight=0.040056)
- accel_norm -> mode_contrast (weight=0.037772)
- radial_motion -> mode_contrast (weight=0.036669)
- sag -> mode_contrast (weight=0.031584)
- compression -> mode_contrast (weight=0.031157)
- force_density -> mode_contrast (weight=0.029568)
