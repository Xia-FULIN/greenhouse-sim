# AGC B0：当前工作区快照增量 r86

日期：2026-09-29  
机器清单：[agc_b0_current_snapshot_20260929_r86.json](../results/agc_b0_current_snapshot_20260929_r86.json)

## 核验结果

- 新增快照，不覆盖冻结 V1 基线或此前 `r74`–`r85` 当前工作区快照。
- 纳入 648 个运行、实验和测试源文件的 SHA-256；本轮 B3/B4 变更涉及的五个运行文件与两个测试文件均在清单中。
- 24 个发布数据文件与原有 `docs/data_manifest.json` 哈希逐项一致。
- GreenLight 与 Greenhouses Modelica Library 的固定版本、官方文档、V1 历史结果与 schema 等保护输入均保留为独立记录。
- 清单中的测试证据仅为本轮定向 B3/B4 集成回归 `91 passed`；没有声称本轮全仓回归通过。
- `formal_prediction_acceptance` 仍为 `not_passed`。工作区快照只支持来源/版本追溯和输入完整性检查，不证明物理模型验证、B7 联合预测门槛或全目标完成。

## 复现

```text
python experiments/run_agc_b0_baseline_audit.py --output docs/results/agc_b0_current_snapshot_20260929_r86.json --snapshot-kind current_workspace_snapshot --test-suite-evidence "Targeted B3/B4 integration regression: 91 passed in 23.19s on 2026-09-29; full suite not rerun."
```
