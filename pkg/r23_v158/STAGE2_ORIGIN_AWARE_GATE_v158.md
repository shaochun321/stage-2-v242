# STAGE2 ORIGIN AWARE GATE v158

## Summary
- rows audited: 8
- allow-stage2-promotion count: 3
- placeholder-ledger count: 5
- manual-review count: 3
- gate actions: {"ledger_only_hold_promotion": 5, "allow_with_origin_warning": 3}

## Strongest gate case
- scale: 55
- seed: seed_7
- case: translation_x_neg
- action: ledger_only_hold_promotion
- severity: 0.921954454774879

## Interpretation
This gate converts the origin-aware comparator into an operational stage-2 policy. Cases that are dominated by origin-induced representation rewrite are not allowed to silently promote new stage-2 interpretations; they are diverted into placeholder-ledger handling instead.
