# PROJECT_TRANSFER_BRIEF_STAGE1_TO_NEXT_CHAT

## 1. 一句话定义项目
这个项目的原始目标，不是先做一个“会学习的脑”，而是先把 **cell sphere 作为物理计算基元** 落地：  
给定统一的元细胞/泡沫网格/接口束结构，在不同运动刺激下，让球体产生 **可分离、可重复、可审计** 的内部响应，再由低复杂度读出恢复语义。

---

## 2. 当前应如何理解 Stage-1
Stage-1 的核心不是“不同尺度原始状态逐点相等”，而是：

- 保持 matter-first / physical-computation-first
- 先证明 cell sphere + foam mesh + interface bundles 这个物理信息单元能稳定地产生结构化响应
- 再证明一个 **低复杂度、非 target-scale probe-informed、non-collapsing** 的 `Phi_main`，能够在受控面板上保持 semantic recoverability
- Stage-1 的主线对象是：**响应是否存在、是否稳定、是否可恢复**
- Stage-1 不是：先脑化、先 Stage-2 化、先把 appendix 理论升格为主线

---

## 3. 当前最可靠的主线基座
建议在后续讨论中把下面三者分开使用：

### 主线 comparator
- **v62 raw/process-only candidate**
- 它是当前最干净的 Stage-1 comparator 语义锚点

### 主线边界文件
- **v97**
- 用来定义 Stage-1 的 philosophy / route / honest boundary
- 关键读法：
  - Stage 2 still closed
  - reader = hierarchical proto-neural ledger
  - not a full neural system
  - `Phi_main` 必须低复杂度、可审计、非 probe-informed

### 当前工作台
- **v125 full-core**
- 原因：
  - full-core 还能跑
  - current workspace checks 能过
  - 它已经包含后段真实压力（semantic divergence / evidence-field divergence）
  - 但不应让这些后段 pressure 反过来重写 Stage-1 主线目标

---

## 4. 基于实测，项目已经做到什么
以下是当前最重要的现实判断：

1. 主链 body 很早就建立了，而且长期比较冻结  
   - 至少从 v62 到 v125，默认 5-case 主链是活的
   - 在多版 full-core 上，默认 process-calculator summary 长期几乎一致

2. 项目已经实现了“细胞球作为物理计算体”的初步落地  
   - cell sphere body
   - foam mesh / tissue core
   - translation / rotation / baseline 等 stimulus protocol
   - process/readout/interface 主链
   - process-calculator 判读
   - shell-interface 聚合
   - protocol 和 tests

3. 项目后来增长最快的不是主链 body，而是围绕主链长出的解释/审计超结构  
   主要包括：
   - baseline / local basin / residual
   - canonicalization / k
   - Phi_k / R_k
   - semantic divergence
   - governance / anti-patch / core-vs-branch

4. v116-v118 是一个关键历史事实  
   - 这些版本虽然叫 restart_full，但实际更像 **branch-local baseline/basin audit workspace**
   - v119/v120 则是在做 full-core reanchor / governance correction

---

## 5. 当前最核心的问题
项目当前最大的问题不是“主链没做成”，而是：

### 问题 A：主线已经够强，但注意力不断被更深分支吸走
每次走到“足够可用”的节点后，项目都会继续追问：
- basin 是否真实
- residual 如何分类
- canonicalization 是否局部闭合
- Phi_k / R_k 如何理解
- 历史语义为什么不再自然成立

这些问题都不是假问题，但叠加起来会导致：
- 主线目标不断被稀释
- appendix/branch 越来越像真正的项目主体

### 问题 B：版本名和版本功能不一致
一些版本名义上是 full-core，但实际上已经主要在做：
- quarter-step probing
- breakpoint localization
- subgrid perturbation stability
- reports/reanalysis/handoff overlays

这会极大增加认知负担。

### 问题 C：项目缺少“当前唯一主线”的重新宣布
现在最缺的不是新理论，而是一句明确的话：
- 当前唯一主线是什么？
- 哪些东西只能算主线证据？
- 哪些东西只是 appendix / branch / governance？

---

## 6. Stage-1 什么时候算“够”
不要把 Stage-1 定义成“所有 residual 都归零”或“所有 appendix 理论都闭合”，那会让 Stage-1 永远结束不了。

建议把 Stage-1 的“足够”定义成以下 6 条都成立：

### Stage-1 sufficiency criteria
1. **主线 full-core 工作区稳定**
   - 至少一个当前 full-core workspace（建议 v125）可重复运行
   - process/readout/interface 主链稳定存在
   - core / branch 边界清楚，branch 不再篡位 core

2. **存在一个 frozen comparator**
   - v62 作为 comparator 不再被悄悄重写
   - 之后的实验都拿它做主线对照，而不是不断改 comparator

3. **存在一个可审计的 Phi_main**
   - 低复杂度
   - provenance-clean（至少 raw/process-only）
   - non-probe-informed at target scale
   - non-collapsing

4. **跨尺度 recoverability 在受控 farther panels 上已反复成立**
   - 至少在当前代表性 farther grammar families / seed expansions 上保持 clean
   - 不靠 target-scale retuning
   - 不靠无限增长的 rescue stack

5. **残差前线被降级为“已知边界”，而不是“主线生死问题”**
   - residual 可以存在
   - 但它们被归类、命名、白盒化
   - 它们不再不断把主线改写成新的本体问题

6. **Stage-2 的进入理由不再是“我还不放心”**
   - 进入 Stage-2 必须基于明确的下一目标
   - 而不是因为 Stage-1 appendix 永远还能再深挖

### 一句话
Stage-1 足够，不等于一切问题都解决；  
而等于：**已经证明这个物理原型足以支撑下一阶段，而不是继续无限自证。**

---

## 7. Stage-2 什么时候进入
建议只在下面条件成立时进入：

### Stage-2 entry criteria
1. `Phi_main` 已经足够干净、足够稳
2. 当前 farther-scale/grammar-family 压力下，主线不是靠持续补丁活着
3. 当前 residual 更像“已知边界”而不是“原型未成立”
4. governance 已经能防止 appendix 反向篡位主线
5. Stage-2 的目标被清楚写出

### Stage-2 目标必须是正向目标，而不是逃避式目标
可接受的 Stage-2 目标例子：
- 引入更真实的内部信号机制
- 引入更强的接口束测量结构
- 引入更复杂的 observability / action loop
- 打开有限的 learning / plasticity / self-supervision branch

不可接受的 Stage-2 进入理由：
- “总觉得还不够成熟”
- “R_k / Phi_k 还可以再分析”
- “某个 appendix 结果还没想明白”

### 一句话
Stage-2 不是“Stage-1 所有分支都想清楚之后”才进入；  
而是“Stage-1 已证明原型成立，并且 Stage-2 有清楚新任务”时进入。

---

## 8. 当前建议的项目分层（非常重要）
今后讨论时强制按这 4 类分：

### A. 主线必需
- cell sphere body
- foam mesh
- interface bundles
- response generation
- process/readout/interface 主链
- current Phi_main comparator

### B. 主线证据
- repeatability
- protocol hardening
- baseline hardening
- process-only cleaner coordinates

### C. 支线研究
- local basin
- residual atlas
- Phi_k / R_k
- k-canonicalization
- semantic divergence

### D. 治理层
- anti-patch
- core vs branch
- provenance notes
- promotion discipline

**纪律：C 和 D 不允许自动改写 A。**

---

## 9. 当前最务实的工作建议
### 现在不要做
- 再开新的更深 appendix 理论
- 提前讲 Stage-2 大理论
- 把 semantic divergence 直接升级成主线本体
- 用 appendix 结果反向重写主线目标

### 现在应做
1. 正式宣布：
   - 当前唯一主线 = Stage-1 物理计算体落地线
2. 正式冻结：
   - v62 = comparator
   - v125 = current full-core workspace
   - v97 = philosophy/route boundary
3. 把 v103–v125 的东西全部分到：
   - 主线 / 证据 / 支线 / 治理
4. 暂停继续加深 branch，先把当前图景说清楚

---

## 10. 下一聊天框可直接沿用的开场提示
你可以直接把下面这段发给下一次对话：

### Copy-paste start
这个项目当前要按四层理解：

1. 主线：cell sphere 作为物理计算体的 Stage-1 落地线  
2. 主线证据：repeatability / protocol hardening / process-only cleaner coordinates  
3. 支线研究：baseline-local-basin / residual / Phi_k-R_k / k-canonicalization / semantic divergence  
4. 治理层：core-vs-branch / anti-patch / provenance / promotion discipline

当前我希望你把：
- v62 视为 frozen comparator
- v97 视为 philosophy/route boundary
- v125 视为 current runnable full-core workspace

并坚持以下纪律：
- Stage-1 目标不再被 appendix 自动改写
- 支线只能提供证据，不能反向定义主线
- 先判断原型是否“足以进入下一阶段”，不要默认 Stage-1 必须无限自证

请优先帮我回答：
1. 当前主线必需项是什么？
2. 哪些东西只是支线证据？
3. Stage-1 现在是否已“足够”？
4. 如果足够，Stage-2 的最小进入定义是什么？
