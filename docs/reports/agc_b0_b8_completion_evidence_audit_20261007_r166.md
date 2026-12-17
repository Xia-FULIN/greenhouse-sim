# AGC B0–B8 完成证据审计 r166

本次审计以 B8 fail-closed 捕获 [`agc_b8_authoritative_gate_inputs_20261007_r263.json`](../results/agc_b8_authoritative_gate_inputs_20261007_r263.json) 为来源。九个批次均仍有未关闭事项；登记证据缺失数为 0，无法解析的 JSON 数为 0；正式预测验收为 `not_passed`，晋级状态为 `hold`，因此不能认定 B0–B8 已完成。

| 检查项 | 结果 |
|---|---:|
| 批次数 | 9（B0–B8） |
| 有未关闭事项的批次 | 9 |
| 登记证据缺失 | 0 |
| 无法解析的 JSON | 0 |
| 正式预测验收 | `not_passed` |
| 晋级状态 | `hold` |
| 完成已证明 | 否 |

最新 B0 工作区快照为 [`agc_b0_current_snapshot_20261007_r368.json`](../results/agc_b0_current_snapshot_20261007_r368.json)，24 个发布数据文件与原 manifest 一致。B8 捕获覆盖 24 个 episodes，`ready=false`；当前指针与不可变捕获一致。B7/B8 捕获构建、门控和完成证据审计定向测试共 110 项通过；全仓测试未重跑。

本轮 B7 新增 8 组共享参数先验向量的 24 小时联合传播：48 条团队轨迹中 40 条完成 288 个五分钟区间；Reference 的 8 条轨迹均在幕上空气相对湿度约 105% 处触发边界错误，其他五队各 8/8 条完成。该实验不是校准后验或预测验证；B7 的时间留出、隔间留出、命令回读和联合预测门仍开放。

证据文件存在、JSON 可解析、数值轨迹能够完成或定向工程测试通过，都不代表温室预测、命令响应或控制效果已通过科学验证。全局状态保持 `model_status=experimental`、`promotion_status=hold`。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r166.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r166.json)。
