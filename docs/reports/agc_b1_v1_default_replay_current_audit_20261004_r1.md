# B1 当前工作区 V1 默认回放核验 r1

机器结果：[agc_b1_v1_default_replay_current_audit_20261004_r1.json](../results/agc_b1_v1_default_replay_current_audit_20261004_r1.json)。

## 结果

- 六队（Tomatonuts、Mugrow、Agrifusion、Reference、IDEAS、Trigger）共比较冻结基线 42 个队伍字段，`audit_pass=true`，状态为 `passed_current_v1_replay_bitwise_exact`。
- 六队均为 `bitwise_exact`；冻结字段差异 0，容差内浮点差异 0。当前审计额外输出的 horizon/时间边界诊断字段列于机器结果，不参与冻结字段匹配。
- `historical_artifact_written=false`；冻结结果 `docs/results/observed_output_replay_v1.json` 未被覆盖。
- 机器结果记录基线、六队数据、天气输入及当前源代码 SHA-256，可复核本次回放上下文。

## 解释边界

这证明当前 V1 默认“实测执行器输出回放”仍复现冻结字段；不证明 V2 物理等价、命令驱动反事实有效或预测验收通过。全局模型状态继续为 `experimental`，`promotion_status=hold`。
