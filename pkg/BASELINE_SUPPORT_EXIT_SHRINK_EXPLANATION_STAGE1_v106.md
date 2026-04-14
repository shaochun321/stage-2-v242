# BASELINE SUPPORT-EXIT SHRINK EXPLANATION STAGE1 V106

大白话：

- v104/v105 证明的是：baseline 的 hard wall 已经不再是“语义一撞就错”。
- 但它还会“漏”，这个漏就是 support-exit。
- v106 这次不是再修 semantic miss，而是专门看看：在已经 accepted 的窄带中心，能不能让它少漏一点。

结果是：

- 能，中心点的 support-exit 从 0.6 降到 0.4。
- 同时 semantic miss 仍然是 0。
- 但 accepted band 没有变宽，所以这还是“中心变厚”，不是“整条带变宽”。

这说明剩下的问题不像前几轮那样还是“看错意思”，更像“虽然没看错，但接得还不够实”。
