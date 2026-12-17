# B0 当前工作区快照 r260

捕获时间（UTC）：2026-10-05T19:56:32.147217+00:00

- Python 源码、实验、测试和工具：833 项，逐文件登记 SHA-256。
- 发布数据 manifest：24 项，全部与既有 manifest 哈希一致。
- 测试证据：2026-10-06: V2 observed CO2 dosage, CO2 actuator, composite flux and runtime/snapshot focused regression: 53 passed. New five-substep 5-minute interval test confirms integrated CO2 dose is applied once and no supply flux persists after the metered interval. Engineering evidence only; full suite not rerun, no AGC valve calibration or prediction validation.。
- 预测验收：not_passed; engineering regression is not predictive validation。
- 此快照记录当前工作区，不取代冻结的 V1 基线；工程回归通过不代表预测验证通过。
- 未修改历史数据或既有快照；模型仍保持 `experimental`，晋级状态保持 `hold`。

机器快照：[agc_b0_current_snapshot_20261006_r260.json](../results/agc_b0_current_snapshot_20261006_r260.json)。
