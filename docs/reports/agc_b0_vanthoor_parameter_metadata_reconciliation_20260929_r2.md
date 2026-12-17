# B0：Vanthoor 参数数值交叉核对与语义风险（r2）

日期：2026-09-29  
状态：数值来源核对已完成；单位语义、AGC 可辨识性、校准和预测验证仍开放。候选保持 `experimental / hold`。

## 问题与来源

本审计回答一个窄问题：本地 31 个 Vanthoor/Katzin 作物候选参数的运行种子，是否逐项等于固定 GreenLight 定义文件中可定位的表值或公式常数？参考来源已通过本地 `reference_kb.py verify`，锁定 GreenLight 提交 `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f`。文件为 `greenlight/models/katzin_2021/definition/vanthoor_2011/crop_vanthoor_2011_chapter_9_simplified.json`，SHA-256：`11572afe8379573504592d290d55ba079f69208c87d2bdd51bff1879a68eeb23`。

可复跑数值映射见[机器交叉表](../knowledge_base/parameter_evidence/v2_vanthoor_numeric_reference_crosswalk_20260929_r2.json)，纳入 B0 缺口索引的[追加 overlay r3](../knowledge_base/parameter_evidence/v2_vanthoor_parameter_metadata_reconciliation_20260929_r3.json)。31/31 个本地候选种子与所定位数值精确匹配：参数表和文档条目使用直接数值解析；果实和叶片采收最大速率从 GreenLight `smoothHar` 定义的最后一个公式实参解析。该核对确认的是“代码数值复现该文件”，不是独立来源的生物学正确性。

## 来源细节与更正

- 多数值来自 Vanthoor 表格/模型定义；`mCo2` 与 `rgr` 在当前定义文件的来源说明指向 GreenLight 较早版本的 `setGlParams.m`。交叉表保留了原文引用和当前固定定义文件版本，未将两个 commit 混为一谈。
- 果实采收最大速率 `5e4` 来自 Katzin 2021 Eq. 7.45 的 `smoothHar` 定义；果实阈值 `300e3` 的来源是 Katzin 2021 p.246。
- 叶片采收最大速率 `1e5` 并非 Katzin 2021 Eq. 7.45。固定定义文件将叶片式关联到 Vanthoor 2011 Eq. 9.47 / Appendix B.5，并明确说明该文献处写 `5e4`，但 Katzin 2021 数据集采用 `1e5`。本地参数来源描述已据此修正；方程和参数数值没有改变。

## 必须保留的语义风险

数值一致不等于量纲一致。上游状态 `cFruit` 声明为 `mg{CH2O} m**-2`，而果实上限 `cFruitMax` 声明为 `mg{fruit} m**-2`，两者被直接放入同一个平滑采收公式比较。当前本地候选沿用该结构，并把状态池登记为 CH2O 质量。我们没有找到可据以推导质量换算或重新解释状态的本地 AGC 证据，因此 overlay 将此项显式标为 `unresolved_unit_semantics_inherited_from_reference_model`；不添加比例因子、不改状态定义，也不声称单位问题已解决。其他参数的来源单位逐项保留，但本次只比较数值，没有完成全参数量纲审查。

另有模型适用性边界：AGC 发布数据没有这些作物碳池及足以独立识别其参数的直接观测。外部参数范围并未由该定义文件提供；不能将这些参考值当作统计先验区间或 AGC 校准值。

## 缺口索引及验证

差距索引[`r9`](../results/agc_b0_parameter_metadata_gap_register_20260929_r9.json)现记录 331 个“有值/明确未知/不适用”字段状态分类，未登记字段出现数为 3,056；286 条记录中 251 条仍有至少一项未登记，35 条当前无未登记字段。该统计是元数据字段覆盖，不等同于模型知识完整或 B0 关闭。

定向回归覆盖参数交叉表、证据 overlay、差距索引、作物增长及 V2 作物/采收边界测试：`49 passed in 91.31 s`。交叉表和 overlay 生成器拒绝覆盖已有版本文件。没有改动作物方程、参数默认值、AGC 原始数据或 V1 默认配置；全仓测试未运行。

## 复现

```powershell
python tools\reference_kb.py verify
python -m experiments.build_vanthoor_parameter_reference_crosswalk
python -m experiments.build_b0_parameter_metadata_gap_register `
  --input docs\results\agc_b0_all_registry_metadata_completeness_20260929_r2.json `
  --output docs\results\agc_b0_parameter_metadata_gap_register_20260929_r9.json `
  --evidence-overlay docs\knowledge_base\parameter_evidence\v2_vanthoor_parameter_metadata_reconciliation_20260929_r3.json
python -m pytest tests\test_crop_growth.py tests\test_v2_conservation_kernel.py `
  tests\test_v2_b3_integrated_crop_harvest_boundary.py `
  tests\test_b0_vanthoor_parameter_reference_crosswalk.py `
  tests\test_b0_vanthoor_parameter_evidence_overlay.py `
  tests\test_b0_parameter_metadata_gap_register.py -q
```

生成器发现非精确数值匹配时会保留 crosswalk 差异并拒绝生成“数值已调和”的 overlay；新增输出须用新文件名，不能覆盖历史证据。
