# B1 当前工作区 V1 默认回放核验 r4

机器结果：[agc_b1_v1_default_replay_current_audit_20261005_r4.json](../results/agc_b1_v1_default_replay_current_audit_20261005_r4.json)。

## 结果

- 本轮 MPC 可写 setpoint 权限边界修改后，重新运行六队 V1 默认实测输出回放；当前 V1 相关源码 SHA-256 已重新记录。
- 六队比较冻结结果的 42 个团队字段：`audit_pass=true`；六队均为 `bitwise_exact`，字段差异 0，容差内浮点差异 0。
- `historical_artifact_written=false`；冻结历史结果 `docs/results/observed_output_replay_v1.json` 未被覆盖。

## 解释边界

这只核验 V1 默认“实测执行器输出回放”的冻结兼容性；不证明 V2 与 V1 物理等价、不证明命令驱动反事实有效，也不构成预测验收。模型状态继续保持 `experimental`，`promotion_status=hold`。
