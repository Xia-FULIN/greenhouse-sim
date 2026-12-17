# B0 当前工作区快照 r168

捕获时间（UTC）：2026-10-04T19:14:30.100253+00:00

- Python 源码、实验、测试和工具：773 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 测试证据：Selected suites: B8 capture builder 47 passed; B1 conservation/snapshot/multinode/ventilation/timestep 145 passed; actuator/composite flux/stability 59 passed; V1 replay/six-team snapshot/airflow 22 passed. These are engineering regressions, not predictive validation. Current-source Oct-15 six-team replay: 5/6 team checks pass; Reference hits the explicit top-air RH boundary at both steps.。
- 预测验收：not_passed; engineering regression is not predictive validation。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261005_r168.json](../results/agc_b0_current_snapshot_20261005_r168.json)。
