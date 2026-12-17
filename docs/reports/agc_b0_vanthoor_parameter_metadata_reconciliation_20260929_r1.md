# B0：Vanthoor 作物候选参数元数据补录（r1）

日期：2026-09-29  
状态：仅证据登记与审计索引补全；B0 未关闭，模型仍为 `experimental`，晋级状态仍为 `hold`。

## 范围与来源

针对 B0 元数据完整性审计中 31 条 `vanthoor_crop.py` 候选参数记录，建立了仅追加的证据 overlay：[`v2_vanthoor_parameter_metadata_reconciliation_20260929.json`](../knowledge_base/parameter_evidence/v2_vanthoor_parameter_metadata_reconciliation_20260929.json)。该 overlay 将本地参数绑定与固定 GreenLight 提交 `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f` 的方程来源登记关联；本地代码中由 Katzin 2021 简化而来的参数仍按各自绑定保留来源，不把全部 31 个参数一概归为 Vanthoor 原始参数。

## 补录内容与未决项

对每条记录仅登记代码/来源明确支持的字段：运行时模型字段、单位、面积基准标签、候选运行值来源、来源版本、证据级别、未校准状态、默认值不得视为 AGC 默认、参数行不适用状态初始化，以及 `parameters=None` 时采用已披露候选参数对象的回退行为。参数不可辨识性和统计先验范围明确记录为未评估/不可用；没有将工程边界伪装成先验，也没有把外部默认值写入 canonical 参数注册表。

数值级 `reference_value` 仍未解决：此轮没有完成 31 个参数逐项对照上游 JSON 数值与方程/变量映射。因此 overlay 的“元数据补齐”不等于数值溯源闭合、参数辨识、AGC 校准或作物预测验证。作物状态初始化属于独立政策，不从参数记录推导。

## 审计结果

- B0 元数据差距索引：[`r7 JSON`](../results/agc_b0_parameter_metadata_gap_register_20260929_r7.json)。相对 r6，新增 248 个明确的字段状态分类；总计 300 个缺口字段被分类为“存在/明确未知/不适用”，未登记字段出现数从 3335 降至 3087。
- 仍有 282 条记录至少包含一个未登记字段，只有 4 条记录没有未登记字段。这里“已解决”是元数据状态登记，不代表科学未知量已经知道；`reference_value` 等数值与来源缺口仍在。
- `tests/test_b0_vanthoor_parameter_evidence_overlay.py` 与原差距索引回归：`3 passed`。
- 未运行全仓测试。原始数据、V1 参数、运行时默认值、验收阈值均未更改。

## 复现

从仓库根目录运行：

```powershell
python -m experiments.build_vanthoor_parameter_evidence_overlay
python -m experiments.build_b0_parameter_metadata_gap_register `
  --input docs\results\agc_b0_all_registry_metadata_completeness_20260929_r2.json `
  --output docs\results\agc_b0_parameter_metadata_gap_register_20260929_r7.json `
  --evidence-overlay docs\knowledge_base\parameter_evidence\v2_vanthoor_parameter_metadata_reconciliation_20260929.json
python -m pytest tests\test_b0_vanthoor_parameter_evidence_overlay.py tests\test_b0_parameter_metadata_gap_register.py -q
```

生成器对现有输出采取拒绝覆盖策略；重跑前应另选新版本文件名。
