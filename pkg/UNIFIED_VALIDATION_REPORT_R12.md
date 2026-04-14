# Unified Validation Report R12

## Status
- Stage-1 mainline alive: True
- Stage-1 process modes match expected: True
- Stage-1 mirror modes match expected: True
- Audit frontend status: semantic divergence localized to evidence fields rather than filesystem state
- Gate stage1 status: closure_phase_active
- Stage-2 pytest: 7 passed

## Stage-2 ledger events
- Default config: {"baseline": 0, "translation_x_pos": 0, "translation_x_neg_shell0_placeholder": 2}
- Shell0 focus config: {"baseline": 0, "translation_x_pos": 0, "translation_x_neg_shell0_placeholder": 3}

## Lineage cells
s0, o0, p0, r0, b0

## Interpretation
This unified workspace preserves the full Stage-1 baseline and successfully carries the later gate, ledger, and Stage-2 branch artifacts in a single tree.
