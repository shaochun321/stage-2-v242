# STAGE2 R8 CONFIGURATION SUMMARY v146

## What changed
R8 upgrades the Stage-2 branch from a fixed code demo into a configuration-driven sandbox.
The branch now supports:
- configurable cell thresholds
- configurable relation gains
- configurable feedback mixing
- configurable placeholder ledger sensitivity

## Config variants
### Default
- `stage2_branch/configs/stage2_default_config_v146.json`
- conservative placeholder sensitivity

### Shell0-focused
- `stage2_branch/configs/stage2_shell0_focus_config_v146.json`
- stronger sensitivity to shell0-selective depletion style events

## Validation
- `pytest -q tests/test_stage2_branch_smoke_v145.py tests/test_stage2_configured_branch_v146.py`
- result: 5 passed

## Observed behavior
### Default config
- baseline: 0 ledger events
- translation_x_pos: 0 ledger events
- translation_x_neg_shell0_placeholder: 2 ledger events

### Shell0-focused config
- baseline: 0 ledger events
- translation_x_pos: 0 ledger events
- translation_x_neg_shell0_placeholder: 3 ledger events

## Why this matters
This gives a controlled way to tune Stage-2 sensitivity without rewriting ontology or replacing
physically interpretable variables with abstract latent activations.
Stage-1 remains fixed. Stage-2 changes now happen through explicit branch configs.
