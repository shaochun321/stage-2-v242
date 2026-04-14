# Baseline Breakpoint Stability Under Subgrid Perturbation Explanation v118

这轮不是重新找断点，而是检查原来定位出的断点在更细的子格点上会不会漂移。

结果是：

- 左断点仍唯一固定在 x = 0.26
- 右断点仍唯一固定在 x = 0.28

也就是说，0.26 / 0.28 这对断点不是粗格点偶然产物，而是在 ±0.005 的局部扰动下仍然稳定。
