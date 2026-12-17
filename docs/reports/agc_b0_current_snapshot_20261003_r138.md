# AGC B0 当前工作区快照 r138

SHA-256 清单见[机器记录](../results/agc_b0_current_snapshot_20261003_r138.json)，文件 SHA-256：`120AB7824331F818F1D791B7A719F67E85326324EAF8D7F93BD671AB9565E0B9`。共记录 745 个运行、测试、实验及工具 Python 源文件；24/24 个发布数据文件与既有 manifest 匹配。

- 本次增加第三个整日数值工况：2024-09-05T21:00Z，六队、0.5 s/1.0 s。该工况依据天气筛选且为事后选择，不是独立留出。
- 六队均完成积分；Mugrow、IDEAS、Trigger 的 indoor-air 温度步长差超过预注册 0.05 °C 阈值，湿度、CO₂和通量残差检查通过。具体值见 B1 第三日审计报告。
- B1 收敛范围测试与 B8 捕获器测试 37 passed；新 B8 当前指针一致性测试待捕获后复核。
- 这项工程数值结果不构成自由运行预测验证；`model_status=experimental`、`promotion_status=hold`。
