# AGC B0 当前工作区快照 r136

SHA-256 清单见[机器记录](../results/agc_b0_current_snapshot_20261003_r136.json)，文件 SHA-256：`2b9b3a3b49b6ee9bc7d1786f7225ddaaac2873ccfbda5b5417ba98e0e464d4ef`。共记录 744 个运行、测试、实验及工具 Python 源文件；24/24 个发布数据文件与既有 manifest 匹配。

- 当前天气预报时序审计及天气强迫契约已记录官方产品更新语义：7 天范围、小时级预期值、每日 2–4 次更新并覆盖旧值；两版官方文档在该段一致。
- 扁平归档没有 forecast vintage 或逐条 available-time；每日更新频率不能映射为单行时间戳。`radiation_sum` 五分钟网格填充值也不证明刷新频率。
- 天气审计、B8 捕获器和权威门禁相关定向测试 35 passed；两项依赖新 B8 指针的断言在刷新后验证。全套测试未在本次设计契约更新后重跑。
- 预测/运营预报门槛仍开放；`model_status=experimental`、`promotion_status=hold`。
