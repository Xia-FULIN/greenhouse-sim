# B0 当前工作区快照 r167

本快照记录 Reference 顶部空气 RH 失败子步的通量/温度归因，以及对归因结果所绑定源码哈希的注册校验。

- Python 源码、实验、测试和工具：771 项，逐文件 SHA-256 已登记。
- 发布数据 manifest：24 项，全部匹配；原始数据哈希未变。
- 两个定向测试模块：45 passed；不是全仓测试，也不是预测验收。
- 在 0.125 s 与 0.25 s 两个被拒绝子步中，顶部空气 RH 子步前已接近 105%；水汽净通量和水汽比变化均为负。Shapley 分解表明水汽变化降低 RH，而温度下降的正向贡献更大，导致子步末 RH 略越界。
- 水汽通量账本求和与净通量闭合；库存变化反算子步时长与两种内部步长一致。B8 捕获器会核对归因 JSON 中登记的源文件哈希。
- 归因限于最后一个失败子步，不解释此前 50 分钟的湿度演化，也不判定凝结参数是否充分。顶部空气湿度仍是隐藏状态先验；未修改物理方程、参数或 RH 边界。
- Reference 单隔间当前源码回放仍于 00:50 UTC 失败。不是六队验收、独立留出、校准或预测验证；模型保持 `experimental`，晋级保持 `hold`。

归因报告：[agc_b1_oct15_reference_rh_boundary_attribution_20261004_r1.md](agc_b1_oct15_reference_rh_boundary_attribution_20261004_r1.md)

机器快照：[agc_b0_current_snapshot_20261004_r167.json](../results/agc_b0_current_snapshot_20261004_r167.json)。
