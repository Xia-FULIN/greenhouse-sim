# AGC B0 当前工作区快照 r59

日期：2026-10-01  
机器快照：[agc_b0_current_snapshot_20261001_r59.json](../results/agc_b0_current_snapshot_20261001_r59.json)

- 共记录 707 个运行、测试、实验与工具 Python 源文件；发布数据集 24 项全部匹配既有 manifest。
- 全仓回归：`uv run --with pytest --with tzdata --with openpyxl python -m pytest -q`，`976 passed in 604.69s`。
- 该结果确认当前测试集通过，不等于独立预测验证、模型参数辨识或真实控制效果验证。
- V1 默认路径仍作为对照；V2/候选模型仍为 `experimental`，晋级状态仍为 `hold`。B0 语义/证据缺口和 B1 接受门槛未因此关闭。
