# STAGE2_METACELL_AND_REGION_RULES_DRAFT_v145

## 目的
这份文件不是材料选型定稿，而是把 Stage-2 的最小结构初稿先落下来：
- 先定义元细胞
- 再定义区域
- 再定义连接和升级规则
- 明确哪些现实系统可参考，哪些不能直接照搬

核心原则：
1. Stage-2 仍然是 physical computation，不退化成纯语义后处理。
2. Stage-2 只做并行 branch，不得反向篡位 Stage-1。
3. `O_k / Phi_k / R_k` 先做成结构角色，而不是直接做成更深 audit 分数。
4. 材料路线先保持 material-agnostic；先把结构和动力学说清楚，再谈硬件映射。

---

## 一、先回答“底料”怎么取

### 不直接把什么当主底料
当前不建议把下面任一项直接当 Stage-2 的唯一主底料：
- 真实神经细胞
- organoid / wet neural tissue
- 全系统忆阻器阵列
- 半炭基半硅基的材料口号

原因不是这些方向没价值，而是：
- 真实神经细胞：实验门槛高、可控性差、接口复杂，不适合作为当前工程主施工路线。
- 纯忆阻器阵列：适合做机制参考，不适合现在就锁死整个系统本体。
- 半炭基半硅基：适合未来硬件映射，不适合作为当前架构定义。

### 当前最合适的取法
Stage-2 当前应采用：
- **结构上**：参考多区域神经系统 / reservoir / layered observability system
- **动力学上**：参考 soft-matter coupling + ionic/memristive gate + threshold/hysteresis
- **工程上**：先做 software/simulation-first branch

也就是：
- substrate 连续性来自 Stage-1 的 cell sphere / foam mesh / interface 逻辑
- 状态门控和局部记忆借鉴 memristive / ionic / OECT 风格
- 区域化和层级化借鉴神经系统，而不是直接复刻神经细胞生物细节

---

## 二、Stage-2 的最小区域

### Region S（substrate region）
定义：
- Stage-1 已有物理底盘继续存在的区域
- 负责真实响应生成
- 不因为 Stage-2 存在而被重写

角色：
- 提供原始动力学
- 提供基础 response field
- 作为所有上层区域的唯一 primary source

### Region O（observability / anchor region）
对应：`O_k`

定义：
- 负责把原始 response field 变成稳定可引用的 anchor / observation token
- 不负责“修复”语义，只负责提供 clean observability handle

角色：
- anchor extraction
- regime tagging
- interface atlas registration
- source provenance handoff

### Region Phi（structured relay / transform region）
对应：`Phi_k`

定义：
- 负责把 Region O 的 anchor/state 变成可传播、可比较、可低复杂度恢复的中间结构
- 这里不是黑盒救援器，而是结构化变换层

角色：
- relay
- transform
- shell/region reindex
- family-consistent low-complexity projection

### Region R（residual / boundary routing region）
对应：`R_k`

定义：
- 负责记录 mismatch、残差、边界情况，并把它们路由到 ledger / guard / escalation policy
- 不是万能纠错器

角色：
- residual routing
- boundary tagging
- escalation gating
- audit ledger writing

### Region B（bridge / cross-region coordination）
定义：
- 负责区域间耦合，不自己创造主语义
- 仅做受治理的跨区中继

角色：
- synchronization
- delay alignment
- gain normalization
- guarded bidirectional coupling

---

## 三、最小元细胞集合

### 1. `substrate_cell`
位置：Region S

作用：
- 继承 Stage-1 的局部物理状态更新
- 不新增高层语义职责

状态字段：
- mass_like_state
- deformation_like_state
- local_flow_state
- stimulus_contact_state
- neighbor_coupling_state

规则：
- 只接受物理耦合更新
- 不直接写 ledger
- 不直接定义 residual semantics

### 2. `anchor_cell`
位置：Region O

作用：
- 从 substrate/interface 读入局部可观测模式
- 输出 anchor token / anchor strength / regime tag

状态字段：
- anchor_strength
- anchor_stability
- source_signature
- shell_or_region_index
- provenance_score

规则：
- 允许 threshold
- 允许 hysteresis
- 不允许直接做高容量 rescue
- 输出必须保留 provenance

现实参考：
- 离子/电化学传感器
- OECT 风格低电压感测单元
- 神经系统里的局部观测/编码而非全脑推理单元

### 3. `relay_cell`
位置：Region Phi

作用：
- 对 anchor/state 做低复杂度 relay 与重索引
- 把局部观测变成可跨区域传播的中间对象

状态字段：
- relay_gain
- transform_mode
- temporal_buffer
- region_index
- consistency_score

规则：
- 允许有限 memory
- 允许 gated propagation
- 不允许在 target task 上做隐式 probe-informed remapping

现实参考：
- reservoir-like local relay
- memristive state relay
- 软物质网络中的迟滞传播单元

### 4. `residual_gate_cell`
位置：Region R

作用：
- 接收 mismatch / divergence / unresolved pattern
- 决定：记录、降级、冻结、升级

状态字段：
- residual_magnitude
- residual_type
- persistence_window
- escalation_state
- ledger_entry_pointer

规则：
- 默认写 ledger，不默认升级
- 满足 stop-rule 时必须冻结为 placeholder
- 只有触发明确升级条件时才允许进入 deeper audit 或 Stage-2 design input

现实参考：
- threshold gate
- hysteretic memory gate
- 类忆阻器的局部状态门

### 5. `bridge_cell`
位置：Region B

作用：
- 做区域间时延协调、增益匹配、受限双向交互
- 不创造新语义，不吞掉 provenance

状态字段：
- delay_state
- gain_state
- sync_state
- coupling_permission

规则：
- 只能按 contract 指定方向读写
- 不允许跨区直接篡改 comparator semantics

---

## 四、连接类型

### C1. local substrate coupling
- `substrate_cell <-> substrate_cell`
- 保持 Stage-1 的物理连续性

### C2. substrate-to-anchor read coupling
- `substrate_cell -> anchor_cell`
- 单向主读链
- 负责把物理态显影成 anchor

### C3. anchor-to-relay transform coupling
- `anchor_cell -> relay_cell`
- 负责低复杂度中继与重索引

### C4. relay-to-residual audit coupling
- `relay_cell -> residual_gate_cell`
- 负责把未闭合或不一致对象交给 ledger / guard

### C5. bridge-mediated cross-region coupling
- `anchor_cell <-> bridge_cell <-> relay_cell`
- `relay_cell <-> bridge_cell <-> residual_gate_cell`
- 只能通过 bridge 受治理地跨区交互

### C6. ledger write coupling
- `residual_gate_cell -> placeholder ledger`
- 默认动作不是 deeper probe，而是写入占位符账本

---

## 五、默认动力学

### O-layer 动力学
- 偏向 sensing / threshold / anchor stabilization
- 允许弱迟滞，避免纯瞬时噪声主导
- 目标是稳定观测，而不是语义修补

### Phi-layer 动力学
- 偏向 relay / alignment / compressive projection
- 有限记忆窗口
- 允许多区域重索引，但必须可审计

### R-layer 动力学
- 偏向 threshold + persistence gate
- 判断问题是：
  - transient
  - stable boundary
  - structural pathology
  - escalation candidate
- 默认先 ledger，后升级

---

## 六、升级/降级规则

### 默认降级规则
一个新 pathology 默认进入 `residual_gate_cell`，并写入 placeholder ledger。只有满足升级条件时才允许继续：
- 改变主线是否成立
- 迫使 comparator 改写
- 迫使 `Phi_main` 改写
- 或直接定义新的 Stage-2 结构需求

### 默认升级条件
必须满足至少一项：
1. 跨 panel / regime 持续出现
2. 已经不能被现有 placeholder 类型吸收
3. 影响 Region O / Phi / R 的区域划分
4. 对 Stage-2 新元细胞设计有直接要求

### 默认停止条件
满足以下四条之一时停止 deeper tracing：
1. 已命名
2. 已定位到结构层
3. 已能区分整体衰减 vs 结构性选择性 pathology
4. 再往下挖只提高解释分辨率，不改主线结论

---

## 七、如何处理 shell0 选择性亏空

当前建议：
- 先作为 `residual_gate_cell` 的标准输入对象
- 在 ledger 中以 placeholder 冻结
- 在 Stage-2 中把它用作 `anchor_cell` 与 `relay_cell` 的设计测试样例

也就是：
- 不再把它默认当作继续追更上游的理由
- 而是当作“Region O / Phi 的设计验收样例”

---

## 八、第一批实验，不是做“大脑”，而是做四个最小实验

### E1. Anchor stability experiment
目标：
- 比较不同 `anchor_cell` 是否能稳定捕捉 shell/regime/sign source

### E2. Relay consistency experiment
目标：
- 验证 `relay_cell` 是否能在不提高黑盒复杂度的前提下维持一致 projection

### E3. Residual ledger routing experiment
目标：
- 验证 `residual_gate_cell` 是否能把 pathology 默认冻结到账本，而不是自动升级

### E4. Cross-region bridge control experiment
目标：
- 验证 `bridge_cell` 是否能协调区域而不吞掉 provenance

---

## 九、当前结论
Stage-2 现在最该做的，不是确定“最终材料学答案”，而是：
- 先把元细胞与区域逻辑写清楚
- 保持 material-agnostic
- 用现实系统做启发，不做直接照抄
- 先做 simulation-first structured branch

一句话：
Stage-2 当前的“底料”应当是 **Stage-1 substrate continuity + memristive/ionic gate inspiration + neural-style regional organization**，而不是直接换成某一种现实器件或活体材料。
