# Baseline Local Basin Breakpoint Localization Mathematical Note v117

记当前局部深度函数为 d(x)。

## 1. 断点位置

当前支持的断点位置为

- x_L = 0.26
- x_R = 0.28

并有短平底区间

- I_core = [0.26, 0.28]

## 2. 分段表达

- d(x)=1/3+(50/3)(x-0.22), x in [0.22,0.26]
- d(x)=1, x in [0.26,0.28]
- d(x)=1-(50/3)(x-0.28), x in [0.28,0.32]

## 3. 含义

这说明当前局部盆地的几何不是单一二次曲面，而是具有两个 breakpoints 的 piecewise-affine 结构。
