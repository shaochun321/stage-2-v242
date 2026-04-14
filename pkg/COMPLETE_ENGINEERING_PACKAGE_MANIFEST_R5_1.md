# COMPLETE_ENGINEERING_PACKAGE_MANIFEST_R5_1

## 目的
这是 R5.1 完整工程包的补充清单。

相对于 R5，R5.1 新增的是“长期不跑偏”的正式结构：
- 根目录启动说明
- Stage-1 门禁脚本
- placeholder 审计账本目录
- Stage-2 branch 骨架目录

## 新增文件
- `README_START_HERE_v125_R5.md`
- `run_stage1_gate_review_v125_r5.py`
- `ledger/placeholders/README.md`
- `ledger/placeholders/translation_x_neg_shell0_selective_depletion_placeholder_v143.json`
- `stage2_branch/README.md`
- `stage2_branch/cells/README.md`
- `stage2_branch/regions/README.md`
- `stage2_branch/coupling/README.md`
- `stage2_branch/policies/README.md`
- `stage2_branch/experiments/README.md`

## 推荐启动顺序
1. 读 `README_START_HERE_v125_R5.md`
2. 跑 `python run_stage1_gate_review_v125_r5.py`
3. 新问题先过 gate review
4. 不是 blocker 的先落 `ledger/placeholders/`
5. 只把结构探索放进 `stage2_branch/`

## 一句话定位
R5.1 不是添加新理论，而是把“不跑偏”的机制正式并入完整工程包。
