# AGC B0 当前工作区快照 r126

SHA-256 文件清单见[机器记录](../results/agc_b0_current_snapshot_20261002_r126.json)。本次记录 741 个运行、测试、实验及工具 Python 源文件；24/24 个发布数据文件与既有 manifest 匹配。

- 已登记新增的控制器行为—V2 物理回放链路、0/5 分钟延迟情景、机器结果、测试及审计报告。
- 控制器行为回放和 B8 捕获器定向测试：25 passed；完整仓库测试未运行。
- V1 默认路径保持独立；V2 仍是候选内核。B1 总体验收未关闭；B7 预测验证未通过。
- B8 保持 fail-closed，`ready=false`；全局 `model_status=experimental`、`promotion_status=hold`。
