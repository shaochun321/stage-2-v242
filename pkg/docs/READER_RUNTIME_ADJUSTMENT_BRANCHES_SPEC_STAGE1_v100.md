# Reader Runtime Adjustment Branches Spec Stage1 v100

Two branch types are allowed in v100:

- **baseline_cover_repair_branch**: may only adjust support/temporal/anchor coupling for the baseline object
- **rotation_support_bridge_branch**: may only adjust recurrent support continuity for the early-soft rotation object

Both branches must remain:
- target-unaware
- ledger-facing
- reversible
- appendix-only
