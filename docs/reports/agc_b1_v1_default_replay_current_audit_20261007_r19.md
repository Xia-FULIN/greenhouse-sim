# V1 冻结基线当前回放审计

状态：`passed_current_v1_replay_bitwise_exact`；六队比较数：6；与冻结基线不一致项：0。

| 团队 | 当前对比状态 |
|---|---|
| tomatonuts | bitwise_exact |
| mugrow | bitwise_exact |
| agrifusion | bitwise_exact |
| reference | bitwise_exact |
| ideas | bitwise_exact |
| trigger | bitwise_exact |

冻结基线 SHA-256：`0445d14a85ac30f96222e9aa6ac8b18abb9d0f6bd09a0bbcc1ecec2327b37117`。

该审计重新运行 V1 observed-output replay 并与历史冻结结果比较；它不验证 V2 等价性、命令驱动反事实或预测性能。V1 原始基线未写入或覆盖。

模型仍为 `experimental / hold`。

机器结果：[agc_b1_v1_default_replay_current_audit_20261007_r19.json](../results/agc_b1_v1_default_replay_current_audit_20261007_r19.json)。
