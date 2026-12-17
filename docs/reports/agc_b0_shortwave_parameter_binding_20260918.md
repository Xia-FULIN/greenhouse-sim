# AGC B0：短波辐射候选参数显式绑定

日期：2026-09-18  
状态：`explicit_bindings_added_audit_only`  
模型状态：`experimental`；晋级：`hold`

## 本次变更

短波 PAR/NIR 候选组件中 21 个活动数值参数新增稳定 `parameter_id`、精确运行字段路径、注册表条目 ID、单位、面积基准、运行值来源和校准状态。覆盖投影捕获因子、PAR 能量比例、PAR 光子换算、覆盖层/节能幕/遮光幕的 PAR/NIR 透射与吸收、冠层消光系数，以及冠层/地面吸收率。

光学参数使用 `docs/results/v2_multinode_parameter_registry_20260917.json` 中 `parameters[12:18]` 和 `parameters[27]` 的定义行。多个 band-specific runtime values 绑定到明确的注册表参数族；每项仍有独立稳定 ID 和字段路径。短波合成配置的全部 21 个实际值均标记为 `synthetic_scenario`、`not_AGC_calibrated`。注册表行提供方程/参数语义锚点，不被误称为运行值来源。

审计生成器输出切换到新文件 [agc_b0_candidate_config_traceability_20260918_r3.json](../results/agc_b0_candidate_config_traceability_20260918_r3.json)，保留 r2 快照。当前组合候选中明确绑定从 **54/251** 增至 **75/251** 个数值配置叶；新增部分是短波组件 **21/21**。整体仍为 `audit_only_partial_explicit_parameter_bindings_not_registry_closed`。名称匹配不计入显式绑定；未绑定的作物、蒸腾、管道和场景参数仍保持未闭合。

## 验收

- 审计校验每个新绑定的稳定 ID 唯一、来源条目存在且参数名一致、字段路径和值与实际运行配置一致，并有单位和面积基准。
- 短波、组合通量和参数追溯定向测试：46 项通过。
- 全量回归：434 项通过。
- r3 机器审计：75 个显式绑定；短波 21 个绑定全部含单位、基准与来源条目。

这些检查只证明参数追溯接口闭合，不证明短波参数的物理准确性、AGC 数据可辨识性或预测有效性。当前短波候选仍是单次通过分配：多次反射、方向性光学和 LED 光谱仍未实现；不得因参数已登记而晋级或称为完整辐射网络。
