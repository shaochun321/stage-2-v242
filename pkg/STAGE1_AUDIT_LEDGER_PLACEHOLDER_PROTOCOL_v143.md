# STAGE1_AUDIT_LEDGER_PLACEHOLDER_PROTOCOL_v143

## 目的
把类似 `shell0` 选择性亏空的问题，先放进一个“占位符审计账本”，
而不是每次一出现就继续无限追上游。

这份协议的目标是：
- 先命名
- 先定位
- 先设触发条件
- 先设链路
- 先规定何时可以停止追踪
- 只有满足升级条件时，才允许继续深挖

---

## 占位符定义
占位符不是“我不知道所以先放着”。
占位符是：

**一个已被观测到、已可定位到某个区域/结构层、但其完整机制尚未闭合的问题对象。**

它必须至少具备：
- 症状名
- 区域/层
- 触发指标
- 当前已知链路
- 阻塞级别
- 升级条件
- 停止条件

---

## 占位符账本字段
每个占位符必须记录：

- `placeholder_id`
- `name`
- `status`
- `track`
- `symptom_type`
- `region_or_layer`
- `entry_observation`
- `trigger_metrics`
- `current_chain`
- `known_non_interpretations`
- `blocker_level`
- `promotion_rule`
- `stop_rule`
- `stage2_relevance`
- `notes`

---

## blocker_level 规则
只允许三档：

### B0 = ledger-only
- 已命名
- 已定位
- 不影响主线成立
- 默认不继续追

### B1 = audit-boundary
- 需要补一层边界说明
- 但不允许升级为主线 blocker

### B2 = true blocker
只有满足下面至少一个条件才允许使用：
- 推翻主线成立
- 迫使 comparator 改写
- 迫使 `Phi_main` 本体改写

默认新问题一律先记为 **B0 或 B1**，禁止直接记为 B2。

---

## shell0 选择性亏空的推荐占位符写法

### 名称
`translation_x_neg_shell0_selective_depletion_placeholder`

### 推荐地位
- `track = audit`
- `blocker_level = B1`

### 区域/层
- 首次可命名层：`mirror_shell_interface`
- 上游关联层：`pre-shell observability / process summary family`

### 触发指标
任一触发即可入账：
- shell0-vs-total deficit 超阈值
- shell0-vs-shell1 deficit 超阈值
- x_neg 相对于 x_pos 在 shell0 support retention 上出现稳定差距
- pre-shell mild asymmetry 与 shell-interface shell0 selectivity 连续共现

### 当前已知链路
- pre-shell mild asymmetry
- shell-interface coordinate introduction
- shell-indexed selectivity amplification
- shell0-selective depletion as auditable symptom

### 当前明确排除的解释
- 不是 generic overall weakness
- 不是“整个对象平均都更差”
- 不是主线整体崩塌

### stop_rule
只要：
1. 上述链路成立
2. 该问题不改写 comparator
3. 该问题不推翻主线成立

就停止继续深挖，并将其冻结为 ledger item。

### promotion_rule
只有当出现下面任一情况，才允许从 ledger item 升级继续追：
- 同类 pathology 开始跨多个 stimulus family 泛化
- 它开始影响 `Phi_main` 的合法性
- 它开始改变 Stage-2 的结构分区方案
- 它不再只是 observability issue，而开始表现为 substrate-level collapse

---

## 设计意义
占位符账本的意义，不是回避问题；
而是把问题从“立刻一路追到底”改成：

**先冻结对象，再按触发条件有纪律地推进。**

---

## 对 Stage-2 的作用
凡是进入占位符账本的问题，默认都同时标记：
- 是否是 `O_k` 输入
- 是否是 `Phi_k` 输入
- 是否是 `R_k` 输入
- 是否影响区域划分
- 是否影响连接设计

也就是说，占位符账本不是只为 Stage-1 止损；
它同时是 Stage-2 的结构设计前置层。
