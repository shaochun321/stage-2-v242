# STAGE2 ORIGIN AWARE GATE v158

This stage adds an operational gate on top of the v157 origin-aware comparator.

The gate's purpose is to prevent stage-2 promotion from silently absorbing origin-induced representation rewrites as if they were stable, bottom-up physical differences.

## Rule summary
- `stable_under_origin_change` with low severity: allow stage-2 promotion.
- `representation_rewrite_dominant` with high severity: hold stage-2 promotion and require placeholder-ledger recording.
- `center_family_drift_dominant`: block promotion and require review.
- `mixed_center_drift_and_representation_rewrite`: block promotion, require ledger, require review.

## Why this matters
The current audited cases are dominated by representation-level rewrite under an origin switch. That means stage-2 should not silently rewrite its own interpretation stack from those cases. The gate turns that observation into an enforceable policy.
