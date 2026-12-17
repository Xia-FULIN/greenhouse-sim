# AGC B0 当前工作区快照 r127

SHA-256 文件清单见[机器记录](../results/agc_b0_current_snapshot_20261002_r127.json)。本次记录 743 个运行、测试、实验及工具 Python 源文件；24/24 个发布数据文件与既有 manifest 匹配。

- 新增登记 Mugrow 单团队全日控制器—V2 物理闭环回放，含 0/5/10/20/30 分钟可用性情景与逐步结果。
- B7 回放专项测试：2 passed；B8 捕获器旧测试（新增发现断言暂未运行）：24 passed、1 deselected。
- 该回放只形成工程路径与残差诊断证据，不是开放环预测验证、因果延迟辨识或控制器复原。
- V1 默认路径保持独立；B1 总体验收未关闭；B7 预测验证未通过。
- B8 保持 fail-closed，`ready=false`；全局 `model_status=experimental`、`promotion_status=hold`。
