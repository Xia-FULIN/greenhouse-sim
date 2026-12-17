# 现有数据复杂度停止规则与运行入口核对 r1

日期：2026-10-20（Asia/Shanghai）  
范围：只核对当前仓库默认模型选择、候选状态推进入口和聚焦回归测试；不运行新的 AGC 参数搜索或长时段回放，不改原始数据、方程、默认配置或晋级状态。  
结论状态：入口核对通过；模型有效性和隐藏状态可辨识性仍未验证。全局继续 `experimental / hold`。

## 工程问题

前序数据审计已建议：隐藏节点若未被现有观测约束，且没有稳定的多输出预测或决策收益，应保留为具名情景或退回较简单结构。本核对回答一个更窄、但必要的问题：当前实际运行入口是否落实了“V1 默认、候选显式 opt-in、候选推进前检查闭合”的约束？

## 代码事实与测试证据

- `SimulatorParameters` 默认构造 `ActionEffectModelParameters()` 和 `StructureModelParameters()`。后者默认 `mode="disabled"`；动作效果模型的 `ventilation_model`、`heating_model`、`screen_model` 默认 `legacy`。所以未显式传入候选配置时，V1 兼容路径仍是运行默认。
- 若显式选择 `shared_airflow_candidate`，但独立旧通风增益仍有值，构造器会拒绝配置，避免同一通风效应重复计入。
- 若同时启用候选结构状态与旧 `thermal_storage_*` 状态，构造器会拒绝配置，避免双重热容量。
- 候选状态推进入口审计记录表明，已检查的多节点/共享通风回放、闭环 pilot、可选候选 profile、CO₂ smoke 和直接 FluxBundle—solver smoke 使用 `require_candidate_closure`；只读配置审计仍可用 `report_only`。三项 `tests/test_t7_candidate_entrypoint_closure.py` 验证可选 profile、CO₂ smoke 及直接 flux/solver 路径。
- 注意：通用 `V2RuntimeConfig` 和 `V2Runtime` 构造接口本身仍允许默认 `closure_policy="report_only"`。因此可证明的是“已审计的候选入口已设置严格门”，不能推成“任何未来新建的 V2 入口都自动严格”。新增状态推进入口必须显式选用严格门并增加入口测试。

聚焦回归命令：

```text
uv run python -m pytest tests/test_action_effect_models.py tests/test_t7_candidate_entrypoint_closure.py tests/test_b0_candidate_closure_gate.py -q
```

结果：`12 passed in 11.16s`。

## 这些证据不能证明什么

测试通过证明被覆盖的默认选择、互斥检查和候选入口闭合契约按代码执行；不证明共享通风、聚合结构、多节点方程在 AGC 现场有效，不证明相关参数可辨识，也不代表这些入口以当前数据获得了独立预测收益。已有 T5/T6/T7 结果仍是开发暴露数据上的条件分析，必须按各自报告的证据边界解释。

## 复杂度决定

1. 当前推荐运行基线保持 V1；默认不增加隐藏结构温度、玻璃/顶部空气/冠层/地面/幕布储能状态。
2. 共享空气流仅作为守恒和明确几何情景候选，不因单元测试通过而进入推荐模型。
3. 只有当候选在预先固定的现有数据窗口上显示跨输出、跨窗口稳定的实际收益，且所有训练近等价参数组给出一致的预测/动作方向，才重新讨论增加复杂度。否则保持情景范围或关闭状态。
4. 现有证据未给出可预注册的业务损失函数或部署决策收益阈值，因此不得临时用拟合改善代替决策价值；若当前数据/任务没有可评价的决策目标，就停止决策效用搜索并如实标记“尚未证明”。

## 依据文件

- `greenhouse_digital_twin/core/simulator.py`
- `greenhouse_digital_twin/climate/action_effect_models.py`
- `greenhouse_digital_twin/climate/structure_models.py`
- `greenhouse_digital_twin/core/v2_config.py`
- `docs/reports/agc_t7_candidate_state_advance_closure_enforcement_20261020_r2.md`
- `docs/reports/agc_existing_data_minimum_model_recommendation_20261020_r1.md`
- `docs/reports/agc_t5_working_residual_likelihood_assumptions_20261020_r3.md`

