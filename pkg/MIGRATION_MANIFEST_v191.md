# MIGRATION_MANIFEST_v191

## 迁移目标

把当前工作从“难以重读的连续审计流”迁成：

- 显式 milestone spine
- 隐式 audit backlog
- 有 stopline 的剩余版本预算

## 不变项

- 保留既有 audit / hypotheses / backup_rejected 文件
- 保留 v125 作为历史底座
- 保留 v176 之后的基线完整包策略

## 新增项

- `STAGE1_MILESTONE_SPINE_AND_FINISH_LINE_v191.md`
- `stage1_milestone_spine_and_finish_line_report_v191.json`
- `stage1_milestone_spine_and_finish_line_summary_v191.json`
