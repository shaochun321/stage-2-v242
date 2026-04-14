# ORIGIN FAMILY PROTOTYPE WITH GATE v160

## What changed
This runner takes the existing v156 origin-family / envelope report and immediately applies the v158 origin-aware promotion gate. The result is no longer just a comparison report. It becomes an execution report that also answers a practical question: **may this case be promoted into stage-2 claims, or must it stay in the placeholder ledger first?**

## Summary
- rows evaluated: 8
- gate actions: {"ledger_only_hold_promotion": 8}
- held cases: ['n55/seed_7/translation_x_pos', 'n55/seed_7/translation_x_neg', 'n55/seed_8/translation_x_pos', 'n55/seed_8/translation_x_neg', 'n384/seed_7/translation_x_pos', 'n384/seed_7/translation_x_neg', 'n384/seed_8/translation_x_pos', 'n384/seed_8/translation_x_neg']
- warning cases: []

## Plain-language interpretation
This closes a gap in the current stack. Before v160, the origin family prototype could show that origin changes reorganize the upper representation, but it still left the user to decide what to do with that fact. Now the system decides automatically: hold, warn, or allow promotion.
