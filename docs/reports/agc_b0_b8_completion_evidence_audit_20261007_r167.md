# AGC B0–B8 完成证据审计 r167

本次审计以 B8 fail-closed 捕获 [`agc_b8_authoritative_gate_inputs_20261007_r264.json`](../results/agc_b8_authoritative_gate_inputs_20261007_r264.json) 为来源。九个批次均仍有未关闭事项；登记证据缺失数为 0，无法解析的 JSON 数为 0；正式预测验收为 `not_passed`，晋级状态为 `hold`，因此不能认定 B0–B8 已完成。

| 检查项 | 结果 |
|---|---:|
| 批次数 | 9（B0–B8） |
| 有未关闭事项的批次 | 9 |
| 登记证据缺失 | 0 |
| 无法解析的 JSON | 0 |
| 正式预测验收 | `not_passed` |
| 晋级状态 | `hold` |
| 完成已证明 | 否 |

最新 B0 工作区快照为 [`agc_b0_current_snapshot_20261007_r369.json`](../results/agc_b0_current_snapshot_20261007_r369.json)，24 个发布数据文件与原 manifest 一致。B8 捕获覆盖 24 个 episodes，`ready=false`；当前指针与不可变捕获一致。B7 配对归因、联合先验传播、B8 捕获构建/门控及完成审计定向测试共 112 项通过；全仓测试未重跑。

本轮新增的 B1/B7 Reference 幕上空气边界审计：同一参数向量、天气、实际执行器和初始化下，基线在 8 个区间后触发 105% RH 硬边界；Greenhouses 玻璃凝结方程候选走完 12 个区间，且共同 8 个端点 RH RMSE 由 6.598 降至 2.860 个百分点。局部子步分解显示温度微降使 RH 越界，水量微变本身略微降低 RH。该单窗口敏感性并不证明隐藏状态或凝结过程真实，也不构成独立预测验证。

证据文件存在、JSON 可解析、短窗候选可运行或定向测试通过，都不代表温室预测、命令响应或控制效果已通过科学验证。全局状态保持 `model_status=experimental`、`promotion_status=hold`。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r167.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r167.json)。
