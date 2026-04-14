# STAGE1_SUFFICIENCY_GATE_AND_STOP_RULE_v143

## 目的
这份文件只做一件事：把“Stage-1 到底什么时候算够”写成硬门槛，避免项目再次滑回“不断深入、不断延期”的状态。

---

## 一句话规则
Stage-1 的“够了”，不是所有问题都解释完；
而是：

**主线已经成立，且任何进一步深挖都只会提高解释分辨率，不再改变主线结论。**

---

## Stage-1 sufficiency gate（必须同时满足）

### G1. 主线 full-core 工作区稳定
- 当前 runnable full-core workspace 可重复运行
- 受控 stimulus 下可产生可分离、可重复、可审计的结构化响应
- 主链入口和核心输出不依赖临时补丁叙述才成立

### G2. 三个固定锚点不再改写
- `v62` = frozen comparator
- `v97` = philosophy / route boundary
- `v125` = current runnable full-core workspace

### G3. 当前 `Phi_main` 满足主线最低要求
- 低复杂度
- 可审计
- non-probe-informed at target scale
- non-collapsing

### G4. farther-scale recoverability 已在代表性受控面板上成立
- 不依赖 target-scale retuning
- 不依赖无限扩大的 rescue stack
- 失败项已进入白盒分类，而不是继续作为“主线未成立”叙述

### G5. 已知 pathology 已被降级为边界项
任一问题只要满足：
1. 已明确命名
2. 已明确定位到某一结构层
3. 已区分“整体衰减”还是“结构性选择性 pathology”
4. 再继续追只会提高解释分辨率，而不会改变主线是否成立

则该问题必须从“主线阻塞项”降级为“审计边界项”。

### G6. Stage-2 的进入理由必须是正向任务
允许进入 Stage-2 的理由必须是：
- 想构建新的结构层
- 想引入新的内部信号机制
- 想做多区域、多层级 observability / action / learning branch

不允许进入 Stage-2 的理由是：
- 还不放心
- 还可以再往上游追
- 还可以再多解释一点 residual

---

## 停工规则（最关键）
以后任何新问题都先问三件事：

1. 它会不会推翻“主线物理原型已成立”？
2. 它会不会要求改写 `v62` comparator？
3. 它会不会要求把 `Phi_main` 升格成更高复杂度本体？

### 判定
- 只要 **三个答案都是否**，该问题自动归入审计线，**不得再阻塞 Stage-1**。
- 只有当其中至少一个答案是“是”，它才有资格继续作为 Stage-1 blocker。

---

## v140-v142 的正式处理规则
v140-v142 应整体冻结为一条已知审计解释链，而不是继续作为 Stage-1 阻塞项。

建议统一命名：

**translation sign-source shell-selectivity observability chain**

### 其中：
- `v140`：不是 generic weakness，而是 shell0-selective depletion
- `v141`：shell-selective pathology 第一次可命名观测发生在 shell-interface
- `v142`：pre-shell mild asymmetry 在 shell-interface 被放大成 shell-indexed observability amplification event

### 治理地位
- 可作为审计账本条目
- 可作为边界说明
- 可作为 Stage-2 结构设计输入
- **不得再默认升级为 Stage-1 blocker**

---

## 一句话结论
Stage-1 的“够了” =

**再往下挖，不会改变主线是否成立，只会让解释更细。**
