# AGC B0 当前工作区快照 r131

SHA-256 清单见[机器记录](../results/agc_b0_current_snapshot_20261002_r131.json)，文件 SHA-256：`e6d990fdd2e58734842132c0811beb237c41907067fd64debc8002fb7f6d0f26`。共记录 744 个运行、测试、实验及工具 Python 源文件；24/24 个发布数据文件与既有 manifest 匹配。

- 本次定向验证：B1 多节点收敛范围与按队伍时间索引测试、B8 捕获器测试，共 33 passed；全套仓库测试未重跑。
- 新增 B1 证据：六队在 2024-09-26 21:00 UTC 起的第二个 24 小时测量天气/执行器回放，0.5/1.0 秒轨迹与通量残差判据通过。该窗口是数值条件情景，不是预留 holdout；详见[审计报告](agc_b1_multinode_additional_day_convergence_20261002_r1.md)。
- `model_status` 继续为 `experimental`，`promotion_status` 继续为 `hold`；预测验证与独立时间/隔间留出仍未通过。
