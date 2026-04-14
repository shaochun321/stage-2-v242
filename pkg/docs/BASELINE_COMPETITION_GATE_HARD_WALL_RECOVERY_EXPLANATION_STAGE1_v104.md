# Baseline Competition-Gate Hard-Wall Recovery Explanation v104

## What changed from v103 to v104

v103 proved that semantic separator tightening helps, but it still left one hard-wall semantic collision alive. v104 asks a narrower question: what if the last failure is caused by competition-gate coupling rather than separator width itself?

## Plain reading

Think of baseline at the hard wall as two voices trying to occupy the same slot. In v103, we narrowed the separator, so they collided less, but they still bumped into each other under the strongest pressure. In v104, we decouple that competition gate a little. The result is not more total support, but less semantic collision.

That is why:

- semantic_miss goes from 0.2 down to 0.0
- stable windows go from 1 to 2
- support_exit stays at 0.6

So the branch works by **stopping the wrong fight**, not by widening the whole support field.

## What this does **not** mean

It does not mean baseline is globally fixed. Too much of the load is still support_exit. The branch is accepted only in the bounded hard-wall sense.
