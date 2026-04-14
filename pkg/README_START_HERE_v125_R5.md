# README_START_HERE_v125_R5

## 这是什么
这是当前 **唯一推荐基线** 的完整工程包入口说明。

这份包的使用纪律不是：
- 一上来继续加深 appendix
- 把审计线结果直接叙述成主线失败
- 把 Stage-2 试验偷偷并入 Stage-1 主链

而是：
- 先确认主线是否仍成立
- 再确认新问题是不是只是审计边界
- 能冻结到账本的，先冻结
- 只有满足升级条件，才允许继续深挖
- Stage-2 只能作为并行结构分支推进

---

## 三轨定义
### 1. 主线
cell sphere 作为物理计算体的 Stage-1 落地线。

### 2. 审计线
R_k / Phi_k / O_k 当前仍主要作为成熟度审计仪、边界说明器、占位符账本输入，
不是项目方向盘。

### 3. Stage-2 预研线
并行结构沙盒。允许构建多层次、多区域、不同元细胞和连接的物理计算分支，
但不得反向篡位 Stage-1。

---

## 固定锚点
- `v62` = comparator
- `v97` = boundary
- `v125` = current runnable full-core workspace

后续任何工作不得默认改写这三个锚点。

---

## 先看哪些文件
### 一层：治理与停工规则
1. `STAGE1_THREE_TRACK_GOVERNANCE_v125_R2.md`
2. `STAGE1_SUFFICIENCY_GATE_AND_STOP_RULE_v143.md`
3. `STAGE1_AUDIT_LEDGER_PLACEHOLDER_PROTOCOL_v143.md`
4. `STAGE1_STAGE2_INTERFACE_CONTRACT_v143.md`

### 二层：Stage-2 设计边界
5. `STAGE2_AUDIT_DATA_SUFFICIENCY_FOR_OK_PHIK_RK_v143.md`
6. `STAGE2_MINIMAL_ARCHITECTURE_BLUEPRINT_v143.md`

### 三层：理念—模块定位
7. `STAGE1_CONCEPT_MODULE_TAG_MAP_v125_R2.md`

---

## 应先运行哪些入口
### 主线检查
```bash
python run_stage1_mainline_checks_v125_r2.py
```

### 审计前台检查
```bash
python run_stage1_audit_checks_v125_r2.py
```

### 综合门禁评审
```bash
python run_stage1_gate_review_v125_r5.py
```

如果要对某个新问题做门禁归类，可以：
```bash
python run_stage1_gate_review_v125_r5.py \
  --issue-name "translation_x_neg_shell0_selective_depletion" \
  --issue-layer "mirror_shell_interface" \
  --stage2-relevant
```

---

## 目录纪律
### `ledger/placeholders/`
放已经命名、已定位、但完整机制尚未闭合的问题对象。
默认先记为 `B0` 或 `B1`，禁止直接作为 `B2` 主线 blocker。

### `stage2_branch/`
放 Stage-2 并行结构分支的骨架与试验。
这里的内容默认不得自动修改主线判定。

---

## 一句话使用原则
**先过门禁，再决定是冻结到账本、继续主线，还是进入 Stage-2 分支。**
