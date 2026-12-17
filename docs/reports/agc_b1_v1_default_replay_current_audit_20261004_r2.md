# B1 当前工作区 V1 默认回放核验 r2

机器结果：[agc_b1_v1_default_replay_current_audit_20261004_r2.json](../results/agc_b1_v1_default_replay_current_audit_20261004_r2.json)。

## 结果

- 本审计在 V2 中央求解器新增 RH 越界诊断后重新运行，按当前工作区 124 个源码文件重新记录 SHA-256，当前哈希差异为 0。
- 六队（Tomatonuts、Mugrow、Agrifusion、Reference、IDEAS、Trigger）与冻结基线比较 42 个团队字段：`audit_pass=true`，六队均为 `bitwise_exact`，冻结字段差异 0，容差内浮点差异 0。
- 回归测试 `tests/test_b1_v1_default_replay_current_audit.py` 与初始状态清单合同测试合计 `3 passed`。
- 运行只读冻结回放结果；`historical_artifact_written=false`，`docs/results/observed_output_replay_v1.json` 不被覆盖。

## 解释边界

该回放只检验 V1 默认“实测执行器输出回放”及冻结字段兼容，不证明 V2 与 V1 物理等价、命令驱动反事实有效或预测性能通过。该次 V2 求解器改动仅扩充状态边界异常诊断字段；即使 V1 回放通过，也不据此扩大为 V2 模型验收。全局模型状态维持 `experimental`，`promotion_status=hold`。
