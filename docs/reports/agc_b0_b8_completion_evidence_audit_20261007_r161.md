# AGC B0–B8 完成证据审计 r161

## 结果

本次审计读取更新后的 B0–B8 登记清单。九个批次均仍有未关闭事项；已登记证据文件缺失数为 0，无法解析的 JSON 数为 0；正式预测验收仍为 `not_passed`，晋级状态为 `hold`，因此不能认定 B0–B8 已完成。

| 检查项 | 结果 |
|---|---:|
| 批次数 | 9（B0–B8）|
| 有未关闭事项的批次 | 9 |
| 登记证据缺失 | 0 |
| 无法解析的 JSON | 0 |
| 正式预测验收 | `not_passed` |
| 晋级状态 | `hold` |
| 完成已证明 | 否 |

## 本轮新增的 B2 证据

新增的 CO₂复位样本对审计被登记到 B2。它记录了六队数据中 436 个累计计数下降样本对的 `energy/co2_dosage` 均为 `1e-10 kg/m²`，在登记容差内近零；但不能据此断言真实零施放或确定区间端点。相应 B2 计量语义、复位对齐及阀门质量流量校准事项仍开放，没有减少 B2 的开放项数量。

本次 B0 工作区快照为 `agc_b0_current_snapshot_20261007_r364.json`，24 个发布数据文件与既有 manifest 一致。当前 B8 fail-closed 捕获为 `agc_b8_authoritative_gate_inputs_20261007_r259.json`，`ready=false`；捕获指针与不可变捕获相符，B8 门控哈希测试 4 项通过。B2 CO₂与 V2 通量、B8 捕获构建/门控组合测试共 209 项通过；全仓测试未重跑。

证据清单完整、JSON 可解析及工程测试通过，均不等于温室预测、命令响应或控制效果已通过科学验证。全局状态保持 `model_status=experimental`、`promotion_status=hold`。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r161.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r161.json)。
