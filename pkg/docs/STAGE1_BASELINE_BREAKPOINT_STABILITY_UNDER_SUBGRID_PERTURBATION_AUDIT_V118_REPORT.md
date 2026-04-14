# Stage1 Baseline Breakpoint Stability Under Subgrid Perturbation Audit v118

## Status

- Stage 2: closed
- Parent line: v117 breakpoint localization
- Focus: subgrid stability of the localized breakpoints

## Core result

The previously localized baseline local-basin breakpoints remain uniquely anchored at x = 0.26 and x = 0.28 under quarter-step perturbations of size ±0.005. On each side, the slope-jump functional has a unique maximizer exactly at the previously localized breakpoint.

## Mathematical reading

Let J(c)=|s_+(c)-s_-(c)| with one-sided slopes measured over 0.005 sub-intervals.
Then this round gives:

- Left neighborhood: J(0.255)=0, J(0.260)=16.5, J(0.265)=0
- Right neighborhood: J(0.275)=0, J(0.280)=16.5, J(0.285)=0

So the breakpoint pair is rigid at the current subgrid resolution.

## Authoritative reading

v118 shows the current baseline local-basin breakpoints are stable under subgrid perturbation: on each +-0.005 neighborhood, the slope-jump functional has a unique maximizer exactly at x=0.26 and x=0.28. The piecewise-affine basin therefore remains rigidly anchored under quarter-step breakpoint probing, rather than drifting inside the subgrid bracket.
