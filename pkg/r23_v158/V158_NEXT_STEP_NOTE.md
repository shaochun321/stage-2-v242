# v158 next step note

v158 turns the origin-aware comparator into an operational gate.

## Current gate outcome
- `ledger_only_hold_promotion`: 5 cases
- `allow_with_origin_warning`: 3 cases

## Practical meaning
This gate now separates cases that should be held in the placeholder ledger from cases that may proceed with a warning. It is the first stage-2 mechanism that converts origin analysis into an actual promotion policy.

## Next natural step
Insert this gate into the configured stage-2 branch runner so every configured run emits gate decisions alongside ledger events.
