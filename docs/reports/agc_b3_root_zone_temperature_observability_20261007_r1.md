# AGC B3 根区相关温度观测核查 r1

## 结论

此前把“AGC 没有根区温度观测”写成事实不准确。官方技术文档将作物描述为盆栽、置于架台，并列出三路土壤温度测量；数据元数据将五个队的对应字段标为 `Substrate Temperature`、`degree_Celsius`、`measurement`。这提供了部分根区相关观测，但尚不能证明三个探头与模型的整棚面积平均根区温度一一对应。

因此，撤回原候选中的 `soil → root_zone` 深层地面土壤传热边。当前实验候选改为显式 `indoor_air ↔ root_zone` 有效热交换，系数仍是分析情景，不用外部默认值冒充 AGC 标定。温度探头仅用于后续观测验证；本次未做状态同化、参数拟合或预测验收。

## 数据检查

检查发布的六个队 CSV 与 `channel_info.json`。对时间列做 ISO-8601 解析；数值统计不插补、不删异常值，仅排除空值和非有限数。含基质温度的五队时间戳无重复、无非递增区间，发布记录间隔均为 5 分钟。

| 团队 | 行数 | 基质温度字段 | 单字段有效率范围 | 三路温度范围（°C） |
|---|---:|---:|---:|---:|
| Agrifusion | 22,621 | 3 | 96.29% | 15.25–29.28 |
| iDEAS | 20,317 | 3 | 95.95% | 17.78–29.40 |
| MuGrow | 20,029 | 3 | 95.93–95.94% | 15.94–29.08 |
| Reference | 21,181 | 0 | — | — |
| TomatoNuts | 22,909 | 3 | 96.00% | 14.62–33.19 |
| Trigger | 22,909 | 3 | 96.15–96.16% | 15.83–31.17 |

有效率高且采样规则，足以支持继续做观测残差和热惯性诊断；但缺测机制、探头在盆内的深度/位置、各探头与植株/盆的对应关系、传感器偏差和整棚代表性尚未确认。Reference 没有此通道，不能将它当成跨六队统一验证指标。

## 可支持与不可支持的结论

- 支持：AGC 部分团队发布了可用的基质温度时间序列；该数据可作为候选热状态的独立观测核验信号。
- 不支持：把任一路基质温度直接视为深层温室土壤温度、全棚根区平均温度或无误差真值。
- 不支持：仅用三个探头就同时辨识热容量、换热系数、灌溉水焓、蒸发潜热和空间差异。
- 未验证：新候选的自由运行预测是否改善、是否跨团队泛化；工程守恒测试不能代替这些验证。

## 可复现证据与代码状态

- 数据审计脚本：[run_root_zone_temperature_observability_audit.py](../../experiments/run_root_zone_temperature_observability_audit.py)
- 机器结果：[root_zone_temperature_observability_audit_v1.json](../results/root_zone_temperature_observability_audit_v1.json)
- 候选方程与限制：[agc_b3_root_zone_thermal_candidate_v2.md](../design/agc_b3_root_zone_thermal_candidate_v2.md)
- 回归：根区热候选、V2 多节点热流、根区反馈、排水及排水通量测试，加上 V1 当前回放审计测试，合计 78 项通过（`python -m pytest` 入口）。V1 审计为六队重放 `passed_current_v1_replay_with_floating_point_roundoff`，差异列表为空；允许的仅为明示容差内浮点舍入差异。

模型保持 `experimental`，晋级保持 `hold`；本次结果不改变 V1 默认路径、V1 冻结基线或正式预测门槛。
