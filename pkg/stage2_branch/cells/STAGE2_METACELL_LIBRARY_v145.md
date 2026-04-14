# STAGE2_METACELL_LIBRARY_v145

## 当前库
- substrate_cell
- anchor_cell
- relay_cell
- residual_gate_cell
- bridge_cell

## 设计纪律
- 所有元细胞先服务于区域角色，不单独定义全局语义。
- 不允许用单个元细胞承担“万能救援器”职责。
- 新元细胞进入库前，必须说明它属于 O / Phi / R / Bridge 的哪一层。
