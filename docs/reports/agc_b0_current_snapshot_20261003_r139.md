# AGC B0 当前工作区快照 r139

SHA-256 清单见[机器记录](../results/agc_b0_current_snapshot_20261003_r139.json)，文件 SHA-256：`B1E46E96F8891E65CD443EDCC6356902F59B76C366CA9121D6DEB2AF9197928C`。共记录 745 个运行、测试、实验及工具 Python 源文件；24/24 个发布数据文件与既有 manifest 匹配。

- 第三个整日多节点数值工况已完成：2024-09-05T21:00Z，六队、0.5 s/1.0 s。该工况为基于天气条件的回顾性选择，不是独立留出。
- Mugrow、IDEAS、Trigger 的 indoor-air 温度节点差异超出预注册 0.05 °C 步长收敛阈值；其他热节点、湿度、CO₂和通量残差检查通过。失败未被平均或隐藏。
- B8 已记录失败队伍和待诊断项；41 项定向 B1/B8 测试通过，包含 r181 指针完整性检查。
- 这是数值积分一致性审计，不是物理方程充分性或预测性能验证；`model_status=experimental`、`promotion_status=hold`，正式 gate `ready=false`。
