# STAGE2 CONFIGURATION GUIDE v146

## Purpose
This note upgrades the Stage-2 branch from a fixed demo into a configuration-driven sandbox.
The point is to keep Stage-2 physically grounded while making thresholds, gains, feedback, and
placeholder sensitivity adjustable without rewriting core code.

## What is configurable
- cell thresholds
- relation gains
- feedback mixing coefficients
- placeholder ledger trigger thresholds
- severity / trigger labels

## Default config
- `stage2_branch/configs/stage2_default_config_v146.json`

Use when you want a conservative branch that keeps placeholder sensitivity close to the current
R7 baseline.

## Shell0-focused config
- `stage2_branch/configs/stage2_shell0_focus_config_v146.json`

Use when you want stronger sensitivity to shell0-selective depletion style boundary events.
This is still an audit/branch setting. It must not be used to redefine Stage-1 success.

## Why this still counts as physical computation
These configs only alter how physically interpretable quantities are mixed and gated:
- strain
- interface_flux
- carrier_density
- anchor_potential
- residual_load
- shell0_bias

They do not replace the branch with abstract latent vectors or generic neural activations.
