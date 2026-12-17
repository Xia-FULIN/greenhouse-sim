# B1.3 中央通量账本实现与验证

日期：2026-09-18  
状态：`implemented_and_regression_verified_for_current_suite`; 整体 B1 仍 `open`。  
模型状态：`experimental`; 晋级状态：`hold`。

## 实施内容

新增不可变 `FluxLedger`，由每个 `FluxBundle` 和固定拓扑逐步构建，随 `StateAdvanceResult` 返回。账本包含：

- 每条空气输运、显热、潜热、水质量、CO₂质量、光子短波、能量短波和长波记录的索引、值、单位、面积基准、source/target、端点是否为内部节点、符号、计算来源、证据等级及 phase-change ID；
- 按类别、节点汇总的净流入速率（正值进入节点，负值离开节点）；
- 作物过程速率、资源增量、相变配对声明的独立记录，避免将不同物理量混入同一速率和；
- JSON 可序列化的 `to_dict()` 输出。

中央守恒求解器现以同一个 ledger reduction 更新热节点、干空气、水、CO₂、表面水和 PAR；作物过程的 CO₂配对仍只筛选来源标记为 crop 的记录，避免将通风或外部施放混入作物吸收核算。原始 bundle 仍用于合同校验和状态边界错误诊断。求解器同时拒绝 source 与 target 相同的自循环边，避免“净值为零”掩盖无意义通量。

公开接口从 `greenhouse_digital_twin.climate` 导出 `FluxLedger` 和 `build_flux_ledger`。V1 未修改。

## 验证证据

- 针对性回归：守恒内核、多节点热湿、V2 runtime/snapshot 共 **92 项通过**。
- 最终全套测试：`py -3.1 -m pytest -q`，**511 passed, 0 failed，307.86 s**。
- 新测试核对源/目标方向、内部热边的正负节点贡献、外部热/水/CO₂边界、ledger 与实际状态更新使用的净通量一致，以及 ledger 汇总对 FluxBundle 记录顺序不敏感。
- 既有测试继续覆盖重复完全相同通量拒绝、相变水质量—潜热率配对、多节点库存和内部交换守恒。

机器可读验收摘要见 [B1.3 账本结果](../results/agc_b1_flux_ledger_implementation_20260918.json)。

## 证据边界和剩余工作

账本证明的是：在已给定的 typed `FluxBundle` 上，记录可追到节点/来源，且中央 updater 使用其汇总速率更新一次。它不是对模型方程真实性或温室预测精度的证明。

完全识别“两个不同来源字符串实际代表同一真实物理效应”仍不能仅由数值账本自动解决。目前跨组件防重依赖 `CompositeFluxGenerator` 中显式的 `exclusive_flux_domains` 与依赖图；因此 B1 后续应继续验证每个运行配置的组件域声明确实覆盖所有 emitted categories，并考虑给单条记录增加稳定 `component_id/mechanism_id`。此外，外边界通量是否完整、太阳能/LED 光学分配是否符合实物、根区/作物参数是否充分仍需单机制解析案例和数据验证。

因此本子项可记为当前接口/积分通路实现完成，但完整机制闭合、所有配置覆盖、长时段稳定包络、checkpoint 全拓扑确定性及 V1 冻结对照仍未验收。工程状态与模型晋级保持分离。
