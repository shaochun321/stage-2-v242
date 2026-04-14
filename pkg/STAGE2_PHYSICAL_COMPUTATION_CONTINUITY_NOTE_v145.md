# Stage-2 仍然坚持物理计算：连续性说明（v145）

## 一句话
Stage-2 不是把工程偷偷改成纯抽象神经网络，而是：
**在 Stage-1 的物理底盘之上，增加多区域、多门控、多账本的结构层。**

## 为什么仍然算物理计算
1. 状态变量仍然用可解释的 substrate-linked quantities：
   - strain
   - interface_flux
   - carrier_density
   - anchor_potential
   - residual_load
   - shell0_bias
2. 区域之间的耦合仍然通过带约束的传递规则，而不是直接使用高维黑盒 embedding。
3. `R_k / Phi_k / O_k` 在这里被实现成 **结构层角色**，不是替代 substrate 的抽象标签。
4. placeholder ledger 只做边界记账，不自动把 residual 修补成“主线成功”。

## 你现在不熟悉的部分，应该怎么理解
把 Stage-2 暂时理解成：
- Stage-1 = 球体本体 + 主线读出
- Stage-2 = 在本体外加一个“观测-中继-残差路由”的受治理外层

它更像给 Stage-1 加一个多区域外壳，而不是换掉 Stage-1 的身体。

## 当前最小代码骨架
代码位于：
- `src/cell_sphere_core/stage2/`
- `scripts/run_stage2_branch_smoke_v145.py`
- `tests/test_stage2_branch_smoke_v145.py`

## 纪律
- Stage-2 branch 成功，不自动等于 Stage-1 主线成功
- Stage-2 不得默认替换 `Phi_main`
- 新 pathology 默认先写入 placeholder ledger
