# STAGE2_CODE_AND_CONFIG_LINEAGE_TAGS_v147

## 目的
把 Stage-1 -> Stage-2 的同源关系写进代码和配置本体，避免它只停留在独立解释文档里。

## 本次新增
1. `MetaCellState.lineage`
2. 默认配置中的 `lineage` 字段
3. `region_lineage` 配置块
4. `scripts/export_stage2_lineage_map_v147.py`
5. `tests/test_stage2_lineage_map_v147.py`

## 结果
现在可以直接从 Stage-2 代码对象反查：
- 继承自 Stage-1 的什么角色
- 对应哪些 Stage-1 模块
- 属于哪些理念标签

## 关键约束
- lineage 是解释与治理元数据，不改变 Stage-1/Stage-2 的权力边界。
- `anchor_cell` / `relay_cell` / `residual_gate_cell` 的 lineage 说明的是祖先角色，不等于这些 cell 自动升格为主线。
