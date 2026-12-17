# B1 候选运行必需通量域契约审计（2026-09-29）

## 工程问题

候选运行闭合审计能否发现“配置中的物理组件声明完整、没有重复所有者，但某个本应存在的物理域完全缺失”？

## 审计结论

此前的 `CompositeFluxGenerator` 能检查已注册组件的通量域所有权、组件声明的类别以及重复域冲突，但没有运行级“预期通量域”清单。因此，它不能从配置本身区分“域不存在是物理上有意关闭”与“所需组件漏接”。V2 启动闭合审计也没有这项预期网络契约。

新增 `required_flux_domains` 配置。组合器现在在参数快照中报告预期域、缺失域和覆盖状态（`not_declared` / `complete` / `incomplete`）；候选运行闭合 finding 独立报告这项检查。`require_candidate_closure` 遇到 `incomplete` 时，会在执行器和通量组件推进之前失败。默认不声明契约的旧组合配置行为不变。

B7 多节点自由运行候选已登记其范围内必需的通风、室外交换、包络/凝结/幕间交换、短波、蒸腾、作物、管路、CO₂、灌溉和雾化组件域；LED 域仅在 LED 候选启用时列为必需。配置顺序与要求域均进入运行指纹，避免同一配置在快照恢复时被错误认作相同。

## 参考依据和证据等级

- 本地首要依据仍是 AGC 技术文档、发布数据和当前拓扑。该改动本身是配置完整性检查，不从上游项目导入运行参数或代码。
- Greenhouses-Library 固定版本 `89ae0e8097eb0751abce2013d304fa5f9c09b885` 用于组件/端口与热质流边界的结构参考；GreenLight 固定版本 `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f` 用于方程和状态溯源。两者仍为 `candidate`，不构成 AGC 参数或控制逻辑证据。
- 当前契约只证明“候选配置声明的域是否都有人负责”，不证明某个域包含正确的节点边、方程，或每个时间步都发出了应有的零/非零通量。它是 B1 配置级门槛，不是 B3 逐节点闭合，也不是预测验证。

## 验证结果

- 组合器、V2 闭合审计和候选快照回归：40 项通过。
- B7 自由运行试验：10 项通过；另对增加域覆盖断言的主 pilot 测试单独重跑，1 项通过。
- 使用严格候选闭合策略进行配置构造审计：`base_led`、`irrigation_scenario`、`fogging_scenario`、`surface_film_candidate`、`pipe_condensation_candidate` 五种配置均为 `review_required`、无 invalid finding，且要求域覆盖完整；审计未推进仿真状态。
- 合成缺域测试确认遗漏 `roof_ventilation` 时会产生 `invalid` 覆盖 finding，严格闭合在状态推进前拒绝该配置。

结果结构化记录：[agc_b1_required_flux_domain_contract_20260929.json](../results/agc_b1_required_flux_domain_contract_20260929.json)。

## 仍未通过的门槛

所有配置继续保持 `model_status=experimental`、`promotion_status=hold`。下一步仍需逐组件检验“域内边”是否覆盖所需的热、水汽、CO₂和辐射作用，并用有激励的组合试验验证状态更新；域名称齐全不能替代这些验证。完整 pytest 全套本次未运行。
