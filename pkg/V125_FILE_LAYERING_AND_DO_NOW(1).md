# V125_FILE_LAYERING_AND_DO_NOW

## 目的
这份文件不是理论总结，而是基于 v125 实际包结构和实际运行结果，对当前工程做三部分拆分：
1. 主线
2. 审计线（R_k / Phi_k / O_k 所在）
3. Stage-2 预研线

---

## 0. 已实际确认的事实
对 v125 full-core 已实际确认：

- `run_current_workspace_checks_v125.py` 可运行并通过
- `analyze_v125_translation_sign_source_evidence_field_divergence_audit.py` 可运行
- `validate_v125_outputs.py` 可运行
- `pytest -q test_v125_translation_sign_source_evidence_field_divergence_audit.py` 通过
- `scripts/` 内仍存在：
  - `run_process_calculator_protocol.py`
  - `run_mirror_shell_interface_protocol.py`
- `src/cell_sphere_core/analysis/` 内仍存在：
  - `process_state.py`
  - `readout.py`
  - `interface_bundles.py`
  - `interface_network.py`
  - `process_calculator.py`
  - `mirror_shell_interface.py`
  - `mirror_channel_atlas.py`

这说明：
- v125 不是纯文档包
- v125 不是 reports-only
- v125 仍然是 **runnable full-core workspace**
- 但 v125 的当前 checks 聚焦的已经是 **translation sign-source / evidence-field divergence**

---

## 1. 三部分拆分

# A. 主线
## 定义
cell sphere 作为物理计算体的 Stage-1 落地线

## 当前在 v125 中应归入主线的文件/模块
### 入口
- `scripts/run_process_calculator_protocol.py`
- `scripts/run_mirror_shell_interface_protocol.py`

### 主体代码
- `src/cell_sphere_core/engine/main_loop.py`
- `src/cell_sphere_core/analysis/process_state.py`
- `src/cell_sphere_core/analysis/readout.py`
- `src/cell_sphere_core/analysis/interface_bundles.py`
- `src/cell_sphere_core/analysis/interface_lineages.py`
- `src/cell_sphere_core/analysis/interface_network.py`  （注意：有修复风险，仍属主链，但需治理）
- `src/cell_sphere_core/analysis/interface_spectra.py`
- `src/cell_sphere_core/analysis/interface_temporal.py`
- `src/cell_sphere_core/analysis/interface_topology.py`
- `src/cell_sphere_core/analysis/process_calculator.py`
- `src/cell_sphere_core/analysis/mirror_shell_interface.py` （注意：有修复风险，仍属主链，但需治理）
- `src/cell_sphere_core/analysis/mirror_channel_atlas.py` （注意：有修复风险，仍属主链，但需治理）

### 当前主线边界文件
- `PROJECT_HANDOFF_STAGE1_v125.md`
- `DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v125.md`
- `PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v125.md`
- `WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v125.md`
- `PHILOSOPHY_AND_DEFINITIONS_STAGE1_v120.md` （若 v125 仍沿用）

## 主线当前唯一问题
主线本身还活着，但已经被更高层 divergence 叙事抢走了注意力。

## 主线当前应做什么
- 保持可运行
- 继续做受控 protocol / repeatability / robustness
- 不允许 appendix 自动改写主线目标

---

# B. 审计线（R_k / Phi_k / O_k）
## 定义
成熟度审计仪，而不是方向盘

## 在 v125 中应归入审计线的东西
### v125 当前前台审计
- `analyze_v125_translation_sign_source_evidence_field_divergence_audit.py`
- `validate_v125_outputs.py`
- `test_v125_translation_sign_source_evidence_field_divergence_audit.py`
- `stage1_translation_sign_source_evidence_field_divergence_audit_v125_analysis.json`
- `STAGE1_TRANSLATION_SIGN_SOURCE_EVIDENCE_FIELD_DIVERGENCE_AUDIT_V125_REPORT.md`
- `TRANSLATION_SIGN_SOURCE_EVIDENCE_FIELD_DIVERGENCE_EXPLANATION_STAGE1_v125.md`
- `TRANSLATION_SIGN_SOURCE_EVIDENCE_FIELD_DIVERGENCE_MATHEMATICAL_NOTE_STAGE1_v125.md`
- `TRANSLATION_SIGN_SOURCE_EVIDENCE_FIELD_DIVERGENCE_TRACE_STAGE1_v125.json`

### 审计工具/appendix-rich 脚本（例）
- `scripts/analyze_mirror_channel_atlas.py`
- `scripts/analyze_process_summary_*.py`
- `scripts/analyze_phase_r*.py`
- `scripts/analyze_stage1_global_overview_*.py`

### 审计相关理论/治理文件
- residual / canonicalization / atlas / governance 一整批文档
- `READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_*.md`
- `FROZEN_LEDGER_BRANCH_RATIONALE_AND_OPERATION_MODES_STAGE1_v120.md`
- `GLOBAL_OVERVIEW_APPENDIX_STAGE1_*.md`
- `RESIDUAL_*`
- `GEOMETRIC_CANONICALIZATION_*`

## 审计线允许做什么
- 测成熟度
- 给出 residual 分类
- 判断当前 evidence field 是否支持某个旧语义
- 给主线提供“边界说明”

## 审计线禁止做什么
- 直接宣布主线失败
- 自动阻止 Stage-2
- 在没有治理说明的情况下篡位主线

---

# C. Stage-2 预研线
## 定义
并行沙盒，不得伪装成 Stage-1 必需项

## 当前在 v125 中还不存在完整 Stage-2 实现
但以下方向应该被明确打上 Stage-2 / parallel branch 标签：
- 更复杂的学习/塑性
- 更强的自监督
- 更复杂的 action / closed-loop
- 更像 neural / proto-neural system 的 reader 扩展
- 新的高容量救援器
- 新的更深 O_k / Phi_k / R_k 机制化叙事

## 规则
只有当主线和审计线边界明确时，Stage-2 预研线才允许继续推进。

---

## 2. 目前 v125 最该做什么（不是“还能做什么”）
### 只做这四件事
1. **正式宣布：当前唯一主线 = Stage-1 物理计算体落地线**
2. **把 v125 当前 divergence 审计降级为“成熟度/边界报告”，不让它接管主线**
3. **把 `interface_network.py` / `mirror_shell_interface.py` / `mirror_channel_atlas.py` 标成“主链中带干预风险的模块”**
4. **停止新增更深 appendix，先把当前主线—审计—预研三轨边界写清楚**

---

## 3. 我对你“下一步到底该做什么”的直接建议
### 不是
- 再继续开新 O_k / Phi_k / R_k 深支线
- 再去追更深 semantic divergence
- 再讲更大的 Stage-2 理论

### 而是
- 让 v125 成为一个“被重新治理过的 current workspace”
- 主线继续跑
- 审计线只测成熟度
- Stage-2 只做最小预研，不再偷偷反定义 Stage-1

---

## 4. 如果下一聊天框继续项目，先上传哪些 v125 文件
### 最小必带
1. `run_current_workspace_checks_v125.py`
2. `PROJECT_HANDOFF_STAGE1_v125.md`
3. `DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v125.md`
4. `PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v125.md`
5. `PHILOSOPHY_AND_DEFINITIONS_STAGE1_v120.md`
6. `scripts/run_process_calculator_protocol.py`
7. `scripts/run_mirror_shell_interface_protocol.py`

### 最好再带
8. `src/cell_sphere_core/engine/main_loop.py`
9. `src/cell_sphere_core/analysis/process_calculator.py`
10. `src/cell_sphere_core/analysis/mirror_shell_interface.py`
11. `src/cell_sphere_core/analysis/mirror_channel_atlas.py`

### 如果要继续看 v125 当前 pressure，再补
12. `analyze_v125_translation_sign_source_evidence_field_divergence_audit.py`
13. `validate_v125_outputs.py`
14. `test_v125_translation_sign_source_evidence_field_divergence_audit.py`

---

## 5. 一句话结论
v125 不是主线已死的包。  
v125 是：**主线仍然活着，但高层 divergence 审计已经压到前台的 full-core workspace。**
当前最该做的不是继续加深它，而是把它重新治理成：
- 主线继续跑
- 审计只测成熟度
- Stage-2 只做并行预研
