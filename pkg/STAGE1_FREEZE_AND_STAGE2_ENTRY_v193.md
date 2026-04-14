# STAGE1 FREEZE AND STAGE2 ENTRY v193

## 这次 v193 在做什么
这次不是继续加 tracing，也不是再回到更深的 shell0 追因。
这次只做一件事：

**把当前 Stage-1 的主线结果冻结成一个可阅读、可执行、可进入 Stage-2 的边界包。**

## 你现在在哪里
你并没有脱离主线。
你现在处在：

- Stage-1 信息生成链实施剖面已经跑通
- 历史遗留偏好已经被识别为来源标签，而不是自动坏东西
- direct driver、negative-branch repair、shell0 n384 定位都已经足够收束

## 当前已经足够冻结的结果
### 1. 历史遗留偏好
- 早期存在 ground-contact / preload / anti-sag 一类历史偏好
- 这些偏好保留为**来源标签**
- 当前工作区的主工作状态已经是 floating regime

### 2. 直接驱动器
- 跨两颗 seed，当前最稳的 direct driver 是：
  `vestibular_rotation_tangential_gain_cut`
- `preload_background_cut` 更像背景约束，不是当前 downstream hardening 的主直接驱动

### 3. 负分支修复目标
- `rotation_z_neg` 的主导 readout 脆弱子项是：`classification_margin`
- 小幅 margin hardening 已经足以救回 `seed7`
- rescue 时不需要提高 `shell_virtualization`
- 所以当前不应先重写底层结构

### 4. shell0 / n384 定位
- 在 n=384 尺度下，shell0 问题第一次强显形的位置更像：
  **mirror-shell / shell-interface**
- 机械峰仍在 outer band，不支持“底层直接塌成 shell0”

## 这意味着什么
### 该冻结的
- 不再扩新的 tracing 分支
- 不再把问题重新推回“必须重写底层结构”
- 不再把 shell0 当作无限上游追因入口

### 该保留的
- 384 作为 shell0 敏感尺度
- 历史遗留偏好作为来源标签
- 负分支 readout boundary repair 作为当前修复层
- Stage-2 以“来源标签 + 信道分类”作为入口

## 你现在该做什么
### 你不用做的
- 不用再试图从所有审计文档里重新拼出主线
- 不用再决定“是不是马上要改底层结构”
- 不用再回到“55 还是 384 谁才是真理”的总争论

### 你现在该做的
把当前主线记成 4 句话：
1. 底层 primitive 会被组织成 process object
2. reader 从某一层开始重组对象
3. 历史遗留偏好要标记来源，而不是直接删除
4. Stage-2 要按“来源标签 + 信道分类”展开

## Stage-2 entry gates
只要下面 4 个 gate 还成立，就停止深挖并进入 Stage-2 scaffold：
1. legacy tagging ready
2. direct driver identified
3. negative-branch boundary repair ready
4. shell0 localized without bottom rewrite

## v193 的结论
v193 不是新实验版本，而是一个**冻结边界版本**。

**如果没有新的失败模式，当前深挖在 v194 结束。**
