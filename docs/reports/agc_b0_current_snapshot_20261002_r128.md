# AGC B0 当前工作区快照 r128

SHA-256 文件清单见[机器记录](../results/agc_b0_current_snapshot_20261002_r128.json)。本次记录 743 个运行、测试、实验及工具 Python 源文件；24/24 个发布数据文件与既有 manifest 匹配。

- 登记 Mugrow 单团队全日控制器—V2物理闭环回放，包含五种显式观测可用性情景及逐步结果。
- B7回放、延迟 sweep 和 B8 捕获器定向测试：27 passed；完整仓库测试未运行。
- 回放是条件性反馈诊断，不是开放环预测验证、Priva控制器复原或因果延迟辨识。
- V1 默认路径保持独立；B1总体验收未关闭；B7预测验证未通过。
- B8保持 fail-closed，`ready=false`；全局 `model_status=experimental`、`promotion_status=hold`。
