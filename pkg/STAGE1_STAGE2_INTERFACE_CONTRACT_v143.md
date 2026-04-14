# STAGE1_STAGE2_INTERFACE_CONTRACT_v143

## 目的
这份文件只做一件事：
明确 **Stage-1 与 Stage-2 的接口契约**，确保 Stage-2 是并行分支，不得反向篡位主线。

---

## 核心原则
Stage-2 允许新增结构层；
但 **不允许默认改写 Stage-1 的判定、锚点、读出和完成条件**。

---

## Stage-1 冻结项（Stage-2 不得直接改写）

### F1. 三个锚点冻结
- `v62` = frozen comparator
- `v97` = philosophy / route boundary
- `v125` = current runnable full-core workspace

### F2. 主线目标冻结
Stage-1 的目标仍然是：
- 证明 cell sphere 作为物理计算体
- 在受控刺激下
- 能产生结构化响应
- 并可由低复杂度、可审计的主读出恢复语义

### F3. 主线默认读出冻结
- `Phi_main` 是 Stage-1 默认主读出
- `Phi_k` 只能在 Stage-2 branch 中作为结构层使用
- 不允许自动升格为主线默认替代物

### F4. 已知审计链冻结
- v140-v142 这类已命名、已定位、已降级的问题
- 默认视为 audit-ledger / boundary objects
- 不允许未经门槛审查再次升级成 Stage-1 blocker

---

## Stage-2 允许做的事
- 新增 Region O / Phi / R 等结构层
- 新增最小元细胞类型与跨区连接
- 用审计账本对象做结构设计输入
- 做 branch-local 的 observability / relay / residual experiments
- 研究多区域、多层级物理计算

---

## Stage-2 禁止做的事
- 以 Stage-2 结果重写 Stage-1 comparator
- 用 Stage-2 branch 的成功叙述替代 Stage-1 full-core success
- 用 Stage-2 residual / observability 结果反向宣布 Stage-1 不够
- 让新的高容量层掩盖原本的主线边界
- 在没有 promotion review 的情况下，把 branch 模块写成主线必需项

---

## 允许从 Stage-2 反馈回 Stage-1 的只有三类内容

### B1. 更清楚的边界说明
例如：
- 某 pathology 第一次在哪层显性
- 哪一类 residual 应视为 boundary

### B2. 更干净的观测工具
例如：
- 更可审计的 atlas / anchor indexing 方法
- 不改变主线 ontology 的观测对齐工具

### B3. 未来可评审的 promotion candidate
前提是：
- 能证明不会改写 comparator
- 能证明不会提高主线默认复杂度
- 能证明不是 probe-informed patch

---

## Promotion review 触发条件
Stage-2 的某个对象/模块，只有满足以下条件才允许申请进入主线评审：
1. 它解决的是主线真实问题，而不是 branch 自己的问题
2. 它不会改变 Stage-1 的已定结论
3. 它不会要求改写 `v62` / `v97` / `v125`
4. 它不会把 `Phi_main` 替换成更高复杂度体系
5. 它能在主线 checks 下被独立验证

---

## 默认工作流
1. 新问题先过 Stage-1 sufficiency gate
2. 若不是主线 blocker，则写入 placeholder ledger
3. 若该对象有结构设计价值，则进入 Stage-2 minimal blueprint
4. Stage-2 的输出默认回到 audit / design docs，而不是回写 Stage-1 判定
5. 只有通过 promotion review，才允许讨论进入主线

---

## 一句话结论
Stage-2 可以大胆做结构；
但 **Stage-1 的主线判定权仍然留在 Stage-1，不在 Stage-2。**
