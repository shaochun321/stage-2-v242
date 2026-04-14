# DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v191

## Route change

v191 不继续增加 tracing 分支。

## Decision

- 接受“关键节点摘出”的建议，但只做 overlay
- 不重构 audit 文件体系
- 写死剩余预算：v192-v194
- 默认在 v194 结束当前 Stage-1 深挖

## Why

- 当前最大问题是 reread difficulty
- 当前边界修复已经显示出 stopline 可成立
- 再继续扩 audit-of-audit 的收益很低
