# OPERATION GUIDE v193

## 最短阅读顺序
1. `STAGE1_FREEZE_AND_STAGE2_ENTRY_v193.md`
2. `CURRENT_PROJECT_STATE_AND_HANDOFF_v193.md`
3. `stage1_freeze_and_stage2_entry_summary_v193.json`

## 当前一句话主线
当前任务是：
**冻结 Stage-1 的信息链主线，并把 Stage-2 建立在“来源标签 + 信道分类”之上。**

## 运行 v193 生成报告
```bash
PYTHONPATH=src python scripts/run_stage1_freeze_and_stage2_entry_v193.py
```

## 跑测试
```bash
PYTHONPATH=src pytest -q tests/test_stage1_freeze_and_stage2_entry_v193.py
```
