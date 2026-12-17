# B0 当前工作区证据快照（2026-09-19，r2）

机器可读清单：[agc_b0_current_snapshot_20260919_r2.json](../results/agc_b0_current_snapshot_20260919_r2.json)

## 当前证据

- `pytest -q`：`571 passed / 0 failed`，耗时 `405.09 s`，解释器为当前项目 Python 3.11.5 环境。
- `docs/data_manifest.json` 中的 24 个数据文件哈希全部匹配；快照同时记录官方文档、历史 V1 输入、源码、测试和实验文件的 SHA-256。
- 版本库没有可作为历史基线的有效 commit；继续使用 SHA-256 清单、未改变的 V1 默认配置和回归测试作为当前工作区冻结方法。
- 快照中的 `formal_prediction_acceptance` 明确为 `not_passed`；571 项工程回归不被解释为预测验证。

## 边界

该快照证明当前输入和源码证据可复核，不证明参数校准、隐藏状态辨识、自由运行预测或模型晋级。模型继续保持 `experimental`，`promotion_status=hold`。

