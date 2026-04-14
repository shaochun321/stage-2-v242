# STAGE2_MINIMAL_ARCHITECTURE_BLUEPRINT_v143

## 目的
这份文件给出 **Stage-2 的最小结构蓝图**，目标不是直接定稿一个最终系统，
而是在 **不篡位 Stage-1** 的前提下，明确：
- `O_k / Phi_k / R_k` 在 Stage-2 里分别对应什么结构层
- 最小需要哪些区域
- 最小需要哪些元细胞类型
- 最小需要哪些连接/链路
- 当前审计账本对象如何作为 Stage-2 的输入先验

---

## 一句话定位
Stage-2 不是“更深的 Stage-1 审计”；
而是：

**在保留 Stage-1 物理计算主线的基础上，构造一个最小的多区域、多层级物理计算分支，使 `O_k / Phi_k / R_k` 从外部审计概念变成系统内部结构层。**

---

## Stage-2 的硬前提（不得改写）
以下内容在 Stage-2 中视为冻结外部锚点：
- `v62` = frozen comparator
- `v97` = philosophy / route boundary
- `v125` = current runnable full-core workspace
- Stage-1 的主线目标仍然是：证明 cell sphere 物理计算体的响应、稳定性与可恢复性
- Stage-1 的 `Phi_main` 仍然是主线默认读出，不允许被 Stage-2 默认替换

---

## 最小区域划分

### Region S：Stage-1 substrate region
**角色：**
- 保留现有 cell sphere / foam mesh / interface bundles 主体
- 继续产生主线受控响应
- 作为所有 Stage-2 结构层的物理上游

**注意：**
- Region S 不是 Stage-2 新设计对象，而是 Stage-2 的输入来源和比较基座

### Region O：Observability / Anchor region
**对应：** `O_k`

**角色：**
- 接收来自 substrate 的多层局部状态与界面投影
- 将原本散落的局部状态整理成可追踪的 anchor / atlas / origin frames
- 负责“在哪一层、哪个区、哪一类对象先变得可命名”

**最低职责：**
- pre-shell / shell-interface / shell-indexed 观测位点统一索引
- 把审计账本中的 placeholder 对象映射到结构位点
- 产生不改变主线判定的观测标签

### Region Phi：Structured transformation / relay region
**对应：** `Phi_k`

**角色：**
- 将 Region O 提供的 anchorized 对象做结构化 relay / recoding / alignment
- 形成中等复杂度的表示，不直接替代 `Phi_main`
- 负责“把差异如何从上游传到下游”说成结构链，而不是只给最终症状

**最低职责：**
- 表示 upstream asymmetry 到 downstream selectivity 的 relay chain
- 提供非黑盒的中间结构变量
- 对主线只输出附加解释，不输出主线替代结论

### Region R：Residual / Boundary routing region
**对应：** `R_k`

**角色：**
- 接收来自 Region Phi 的 mismatch / miss / collapse / support deficit 对象
- 将残差对象归类、路由、降级为边界说明
- 决定哪些问题进入审计账本，哪些问题允许升级为 Stage-2 设计输入

**最低职责：**
- residual taxonomy
- boundary tagging
- placeholder lifecycle management
- 不允许自动把 residual 反向升级为 Stage-1 blocker

---

## 最小元细胞类型

### 1. Substrate cell（沿用）
**所在区域：** Region S

**职责：**
- 继续承载 Stage-1 物理计算主体
- 不因 Stage-2 而改变默认本体地位

### 2. Anchor cell
**所在区域：** Region O

**职责：**
- 绑定局部可观测位点
- 维护 origin / shell / interface / temporal 索引
- 将局部信号编目成结构可引用对象

**适合输入：**
- pre-shell asymmetry
- shell-interface coordinates
- bundle-local observables

### 3. Relay cell
**所在区域：** Region Phi

**职责：**
- 承接 Anchor cell 的对象
- 执行有限结构化变换、对齐、转译、级联
- 让“从上游轻微偏差到下游强显性 pathology”的链路可表达

### 4. Residual gate cell
**所在区域：** Region R

**职责：**
- 接收 relay 结果中的 miss / deficit / boundary objects
- 执行 residual 分类与路由
- 决定写入账本、继续观察、还是允许进入 Stage-2 设计回路

### 5. Region bridge cell（可选）
**所在区域：** O <-> Phi 或 Phi <-> R 边界

**职责：**
- 作为跨区门控和限流单元
- 防止 Region O / Phi / R 的回路直接污染 Stage-1 substrate

---

## 最小连接类型

### C1. S -> O 观测连接
- 从 substrate / interface / shell 状态到 observability anchors
- 只读、非篡改优先

### C2. O -> Phi 结构 relay 连接
- 将 anchorized 对象输入到结构化表示层
- 目标是让链路显式，而不是黑盒压缩

### C3. Phi -> R 残差投递连接
- 将结构化差异、mismatch、边界对象送入 residual routing 层

### C4. R -> Phi 限定反馈连接
- 只允许作为 Stage-2 branch 内部修正/分流
- 不允许默认反写 Stage-1 主线结论

### C5. R -> ledger 审计账本写入连接
- 将对象写成 placeholder / boundary / maturity item
- 这是默认出口，不是继续追上游

---

## 当前可直接用作 Stage-2 输入的账本对象

### 一级对象（可直接入图）
- sign-source divergence
- shell0-selective depletion
- pre-shell asymmetry
- observability amplification

### 当前推荐映射
- `pre-shell asymmetry` -> Region O 的 anchor objects
- `shell-interface coordinate introduction` -> Region O / Phi 交界对象
- `shell0-selective depletion` -> Region R 的 boundary object
- `observability amplification` -> Region Phi 的 relay-chain object

---

## 第一个最小原型应回答的 4 个问题
1. 某个已知 pathology 第一次在哪个结构层变得可命名？
2. 上游 mild asymmetry 如何沿 relay chain 变成下游 selectivity？
3. 哪些 residual 只应写入账本，而不应再阻塞主线？
4. 哪些对象足以作为新元细胞/新连接设计的输入？

---

## 当前不应该直接做的事
- 直接定稿完整多区域系统
- 直接定稿完整学习律 / 塑性律
- 直接让 `Phi_k` 替代 `Phi_main`
- 让 Region R 的 residual 分类自动反定义 Stage-1 是否成立
- 用高容量黑盒层覆盖 Region O / Phi / R 的结构角色

---

## 推荐的第一批最小实验

### E1. Anchorization experiment
目的：
- 把 pre-shell / shell-interface / shell-indexed 三层对象统一到 Region O 的 anchor atlas

### E2. Relay-chain experiment
目的：
- 显式表示 mild asymmetry -> shell-indexed selectivity 的链路

### E3. Residual-ledger experiment
目的：
- 把 shell0-selective depletion 等 pathology 默认写入审计账本，而不是自动升级为 Stage-1 blocker

### E4. Design-input experiment
目的：
- 判断某个 residual 对象是否已经足够支持新元细胞 / 新连接设计

---

## 一句话结论
Stage-2 的最小蓝图，不是再去“更深解释 Stage-1”；
而是：

**把已经在审计线上出现的对象，变成一个最小多区域物理计算分支中的内生结构层。**
