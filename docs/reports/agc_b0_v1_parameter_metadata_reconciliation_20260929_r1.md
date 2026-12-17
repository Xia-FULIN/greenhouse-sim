# B0：V1 运行参数与敏感性情景元数据对账（r1）

日期：2026-09-29  
状态：V1 参数字段映射审计完成；B0 全局参数/字段证据仍未闭合。模型保持 `experimental / hold`。

## 本轮审计

对 `docs/parameter_registry_v1.json` 和 `docs/parameter_scenarios_v1.json` 的 78 个运行参数、78 个敏感性情景，逐项核对运行时注册表、情景生成器和本地代码字段。映射脚本从 `runtime_parameters.py` 的数据结构与工厂写入路径中提取字段，不按名称猜测。78 个参数名均有显式映射，共 80 个直接字段绑定；两项映射至两个消费字段：CO₂最大注入请求分别落到 limits 与 CO₂组件，节能幕热损失系数分别落到 climate 与 screen 参数。

这些数值只被标记为 V1 profile 可用的现行默认值；不能据此作为 AGC 全局默认值或 V2 默认值。78 项均未标记为校准值，也没有声称存在独立参考值、统计先验范围或参数可辨识性证据。场景上下界仅是工程敏感性范围，不是概率分布。缺少必需注册项时的失败行为和场景生成回退均保留为显式说明。

## 缺口索引影响

将本轮新增映射与既有证据 overlay 合并后，缺口索引从 r10 更新为 [r11](../results/agc_b0_parameter_metadata_gap_register_20260929_r11.json)，其引用的合并 overlay 为 [r1](../knowledge_base/parameter_evidence/v1_runtime_and_scenario_metadata_reconciliation_20260929_r1.json)。本次索引共将 2,437 个字段状态登记为已分类；仍有 950 个字段出现未登记、95 条记录至少有一个字段不完整，191 条记录当前没有未登记字段。

该计数表示元数据字段分类覆盖，不代表数据记录缺失消失、物理方程闭合、参数已辨识或模型验证通过。V1 参数逐项登记仅覆盖指定参数注册与场景清单；其他设备、运行配置、文档冲突和数据通道仍有未决项。

## 验证与边界

- `tests/test_b0_v1_parameter_metadata_overlay.py`、`tests/test_b0_v1_scenario_bound_audit.py`、`tests/test_scenario_registry.py`：`7 passed`。
- 测试确认参数和情景数量、字段映射、V1-only 默认许可、未校准状态、无虚构先验，以及新缺口索引摘要。
- 不修改 V1 运行方程、默认值、控制链、原始数据、历史结果或 V2 默认配置；没有把外部项目参数提升为 AGC 参数。
- 该工作只推进 B0 参数可追溯性，不代表 B0 关闭，也不改变 B1 的系统级守恒/物理闭合验收状态。

## 复现

```powershell
python -m pytest tests\test_b0_v1_parameter_metadata_overlay.py tests\test_b0_v1_scenario_bound_audit.py tests\test_scenario_registry.py -q
python -m experiments.build_v1_parameter_metadata_overlay `
  --output docs\knowledge_base\parameter_evidence\v1_runtime_and_scenario_metadata_reconciliation_20260929_r2.json
python -m experiments.build_b0_parameter_metadata_gap_register `
  --input docs\results\agc_b0_all_registry_metadata_completeness_20260929_r3.json `
  --output docs\results\agc_b0_parameter_metadata_gap_register_20260929_r12.json `
  --evidence-overlay docs\knowledge_base\parameter_evidence\v1_runtime_and_scenario_metadata_reconciliation_20260929_r1.json
```

审计输出采用新版本路径，历史快照与冻结 V1 基线不覆盖。
