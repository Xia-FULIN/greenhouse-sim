# AGC B0 当前工作区快照 r1

日期：2026-09-30  
机器清单：[agc_b0_current_snapshot_20260930_r1.json](../results/agc_b0_current_snapshot_20260930_r1.json)

## 结果

- 从 `agc_b0_current_snapshot_20260929_r113.json` 派生新快照，没有覆盖冻结的 V1 基线或既有快照。
- 重新计算并记录 693 个运行、实验、工具和测试源文件的 SHA-256。
- 对照原始 `docs/data_manifest.json` 重算 24 个发布数据文件的字节数和 SHA-256；24/24 匹配，未发现数据清单差异。
- 重新核验主官方文档和 20240628 对照文档的可读性、字节数及 SHA-256；两份文档哈希与前一快照一致。
- `tools/reference_kb.py verify` 返回 `VERIFY OK`。
- 快照所记录的工程回归为：全量 pytest 882 项通过；B0/B4/雾化定向测试 62 项通过。该结果不等于物理模型预测验证。

## 冻结基线边界

本文件是当前工作区快照，不是新的 V1 基线，也没有更改默认模型、历史结果或验收阈值。预测验收仍记录为 `not_passed`。

冻结清单记录的 `schema_map.json` 哈希是 `a80f99b2188314aadc97bac4b5ef1e54fe9e3b0f333f236d6aed429093c42aca`；本快照中的当前版本哈希是 `09401782014790ee1bad66d1e54342e8012f9da7d4f1705b0090aa9e0a6f3726`。既有冻结差异审计指出旧文件字节不可得，因此无法确认具体字段变更、作者或意图；此差异保持显式，不通过改写冻结清单消解。

## 重现

```powershell
py -3.11 tools/audit_b0_workspace_snapshot.py `
  --source-snapshot docs/results/agc_b0_current_snapshot_20260929_r113.json `
  --output-json docs/results/agc_b0_current_snapshot_20260930_r1.json `
  --test-suite-note "Full pytest: 882 passed in 747.00s on 2026-09-30; focused B0/B4/fogging tests: 62 passed; reference knowledge base verification: VERIFY OK. Engineering and audit regression only; not predictive validation."
```

状态仍为 `model_status=experimental`、`promotion_status=hold`。
