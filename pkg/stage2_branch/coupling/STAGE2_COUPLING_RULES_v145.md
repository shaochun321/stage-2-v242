# STAGE2_COUPLING_RULES_v145

## 连接类型
- substrate-to-substrate
- substrate-to-anchor
- anchor-to-relay
- relay-to-residual
- bridge-mediated cross-region
- residual-to-ledger

## 禁止事项
- 不允许跨区直接回写 comparator semantics。
- 不允许绕过 bridge 做任意双向耦合。
- 不允许 residual cell 直接接管主线读出。
