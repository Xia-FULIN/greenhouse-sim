# AGC B0 当前工作区快照 r135

SHA-256 清单见[机器记录](../results/agc_b0_current_snapshot_20261003_r135.json)，文件 SHA-256：`10a72aca323462bd4b3034607698112877e1fadba54ad394da442969d0756d31`。共记录 744 个运行、测试、实验及工具 Python 源文件；24/24 个发布数据文件与既有 manifest 匹配。

- 当前版本定向测试：天气预报时序审计、B8 捕获器与权威状态门禁，37 passed。
- 官方文档审计确认：七日预测、逐小时预期值、气候计算机每日 2–4 次更新并覆盖旧值；两版在该段语义一致。
- 归档 CSV 没有逐记录 issue-time、available-time 或 forecast vintage；因此仍不能进行 operational forecast skill 评分。`radiation_sum` 五分钟填充不代表五分钟预测更新。
- 全仓测试未在本次天气语义改动后重跑；模型状态保持 `experimental/hold`。
