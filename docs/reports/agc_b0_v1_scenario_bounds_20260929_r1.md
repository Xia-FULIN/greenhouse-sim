# B0：V1 参数场景范围边界核查与修正（r1）

日期：2026-09-29  
状态：场景注册表与参数边界一致性通过；范围仍是 `provisional_engineering_range`，不是统计先验、后验区间或 AGC 校准结果。

## 发现

对 `docs/parameter_registry_v1.json`、`docs/parameter_scenarios_v1.json`、V1 运行注册表及范围生成器做逐参数核对：参数/场景均为 78 条，文档值与运行时生成值在 78/78 参数上完全一致。但修正前有一项范围超出注册上限：`blackout_screen_transmission_reduction` 的场景为 `[0.6375, 0.85, 1.0625]`，注册界限为 `[0, 1]`。修正前场景文件 SHA-256 为 `b6e5b8dd025f15b6f2cc6328f2391760f9f547701da25805a895cf14e0d4496c`。

这是范围生成器按 base 值乘高侧系数、但未尊重参数界限造成的；并非 AGC 数据或参数注册值错误。V1 计算在遮光透射中还有 `max(0, ...)` 截断，因此越界系数会在高幕位下被遮蔽为零透射平台，但在部分幕位时会过度削减辐射。该情景会扭曲敏感性分析。

## 修正

`default_scenario_values()` 现对情景 low/high 按各自 `ParameterDefinition.lower_bound/upper_bound` 裁剪，同时保留 base 原值并维持 `low ≤ base ≤ high`。因此遮光屏 high 由 `1.0625` 降至 `1.0`。已同步更新 `docs/parameter_scenarios_v1.json`，增加测试确认：

- 每个 low/base/high 均在相应注册界限内；
- 检入的 JSON 与运行时生成器完全一致；
- 所有 78 组仍标为临时工程敏感性范围，不是概率区间。

未改变 V1 运行参数、控制逻辑、历史 V1 基线、AGC 原始数据或验收阈值。其他 77 组没有发现同类注册边界越界。

## 验证与当前记录

- `tests/test_scenario_registry.py`、`tests/test_b0_v1_scenario_bound_audit.py`：`6 passed`；V1 范围 78/78 合法，注册表与场景文档均与代码一致。
- 机器审计：[`agc_b0_v1_parameter_scenario_bounds_20260929_r1.json`](../results/agc_b0_v1_parameter_scenario_bounds_20260929_r1.json)。
- 因场景 JSON 更新，B0 全登记元数据审计重算为 [r3](../results/agc_b0_all_registry_metadata_completeness_20260929_r3.json)，缺口索引重算为 [r10](../results/agc_b0_parameter_metadata_gap_register_20260929_r10.json)。字段缺口统计不因边界数值修正而减少：仍有 3,056 个未登记字段出现、251 条记录含至少一个未登记字段。

## 复现

```powershell
python -m pytest tests\test_scenario_registry.py tests\test_b0_v1_scenario_bound_audit.py -q
python -m experiments.audit_v1_scenario_bounds
python -m experiments.audit_b0_unified_parameter_metadata `
  --output docs\results\agc_b0_all_registry_metadata_completeness_20260929_r3.json
python -m experiments.build_b0_parameter_metadata_gap_register `
  --input docs\results\agc_b0_all_registry_metadata_completeness_20260929_r3.json `
  --output docs\results\agc_b0_parameter_metadata_gap_register_20260929_r10.json `
  --evidence-overlay docs\knowledge_base\parameter_evidence\v2_vanthoor_parameter_metadata_reconciliation_20260929_r3.json
```

新审计产物采用拒绝覆盖策略；已有历史 JSON 作为时间点证据保留。
