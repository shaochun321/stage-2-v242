# Baseline Breakpoint Stability Under Subgrid Perturbation Mathematical Note v118

记深度函数为 d(x)，并定义一侧斜率：

- s_-(c) = (d(c)-d(c-0.005))/0.005
- s_+(c) = (d(c+0.005)-d(c))/0.005

定义 slope-jump functional：

- J(c) = |s_+(c)-s_-(c)|

## 左侧断点邻域

- J(0.255)=0
- J(0.260)=16.5
- J(0.265)=0

## 右侧断点邻域

- J(0.275)=0
- J(0.280)=16.5
- J(0.285)=0

所以在当前 quarter-step 分辨率下，J(c) 的唯一极大点分别是 0.26 和 0.28，说明断点位置具有子格点稳定性。
