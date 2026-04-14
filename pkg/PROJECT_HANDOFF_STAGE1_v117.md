# Project Handoff Stage1 v117

## What v117 did

v117 localized the current baseline local-basin breakpoints and confirmed that the best current object is a symmetric piecewise-affine basin with exactly two breakpoints at x=0.26 and x=0.28, enclosing a short flat core on [0.26, 0.28].

## Why this matters

This turns the recent basin language into a sharper local geometry statement. The object is not just symmetric and piecewise-affine by appearance; it now has explicit breakpoint localization.

## Local migration / repro

Use `WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v117.md` and `run_current_workspace_checks_v117.py` after extracting the full package.

## Current next step

The natural next step is a baseline-only local-basin breakpoint stability audit under sub-grid perturbation.
