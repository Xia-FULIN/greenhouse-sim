# B1.5 通量记录组件归属与账本溯源

日期：2026-09-18  
状态：`implemented_and_regression_verified`; B1 总体验收仍 `open`。  
模型状态：`experimental`; 晋级状态：`hold`。

## 实施结果

`FluxRecord` 及作物过程、作物生长、资源增量和相变耦合记录新增可选 `component_id`、`mechanism_id` 字段，保留旧构造调用兼容。`CompositeFluxGenerator` 对每个非诊断输出记录写入其绑定的稳定组件 ID；若生成器预先声明了不同组件 ID，组合器拒绝该记录，避免归属被覆盖或伪造。组合配置版本升至 4，并明确记录组件归属策略。

中央 `FluxLedger` 保留边通量、作物过程、资源和相变记录的组件/机理字段。账本导出增加 `ownership_audit`：逐步给出记录总数、已归属/未归属数量、组件归属状态，以及稳定机理 ID 覆盖情况。账本 schema 升至 `agc-v2-flux-ledger-v2`。

直接传入求解器、未经过组合器的 FluxBundle 仍兼容；这类记录不会被默认为有组件归属，账本会显示 `incomplete_component_attribution`。因此不同运行链的覆盖状态可被区分，而非静默假定完整。

## 证据边界

- `component_id` 将实际记录连接到 Composite 配置中的组件及其 `exclusive_flux_domains`，支持后续导出结果与配置联表审计。
- `mechanism_id` 字段已提供，但当前通量生成器尚未系统填充。`calculation_source` 仍提供描述性方程/来源信息，却不是稳定、规范化的机理 ID；账本会显式报告机理 ID 未覆盖。
- 组件级独占域尚未落实到单条记录的精确机理域。一个组件可能声明多个域、一个类别也可能含多种机制，因此不能把组件的全部域复制到该组件每条通量上冒充精确映射。
- 组件 ID 只能证明软件记录来自哪个生成器绑定，不能证明方程物理正确或跨组件因果效应已完全去重。

下一步应由各生成器按方程/过程给稳定 `mechanism_id`，并为记录建立经审查的精确物理域映射；随后才能进行记录级跨组件重叠诊断。此项不改变模型方程、V1 路径、校准或晋级状态。

## 验证

- 通量组合、中央守恒和多节点热湿等定向测试：**113 passed**。
- 记录归属冲突拒绝、组合器自动标记、账本归属完整/缺失计数测试均通过。
- 最终定向回归：**113 passed, 0 failed**。
- 最终全套测试：`py -3.1 -m pytest -q`，**514 passed, 0 failed，327.69 s**。

机器可读摘要见 [B1.5 记录归属审计](../results/agc_b1_record_component_provenance_20260918.json)。
