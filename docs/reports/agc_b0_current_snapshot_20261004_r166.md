# B0 当前工作区快照 r166

本快照新增 2024-10-15 Reference 顶部空气 RH 失败子步的可复跑通量/温度归因复核，并维持 B1 边界故障开放状态。

- Python 源码、实验、测试和工具：771 项，逐文件 SHA-256 已登记。
- 发布数据 manifest：24 项，全部匹配；原始数据哈希未变。
- 两个定向测试模块：45 passed；不是全仓测试，也不是预测验收。
- 在 0.125 s 与 0.25 s 两个被拒绝子步中，顶部空气 RH 子步前已接近 105%；水汽净通量和水汽比变化均为负。水汽变化单独降低 RH；温度下降的 Shapley 贡献为正且更大，导致子步末 RH 略越过上限。
- 水汽通量账本求和与净通量闭合；以水汽库存变化反算的子步时长与 0.125 s、0.25 s 一致。
- 该归因只说明最后一个失败子步的局部机制，不说明前 50 分钟如何接近饱和，也不判定凝结系数是否足够。顶部空气湿度仍是隐藏状态先验；不更改凝结参数或 RH 边界。
- 当前源码 Reference 单隔间仍在同一 00:50 UTC 边界失败。不是六队验收、独立留出、校准或预测验证；模型保持 `experimental`，晋级保持 `hold`。

归因报告：[agc_b1_oct15_reference_rh_boundary_attribution_20261004_r1.md](agc_b1_oct15_reference_rh_boundary_attribution_20261004_r1.md)

机器快照：[agc_b0_current_snapshot_20261004_r166.json](../results/agc_b0_current_snapshot_20261004_r166.json)。
