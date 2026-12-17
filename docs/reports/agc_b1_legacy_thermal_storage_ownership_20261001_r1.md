# B1 旧热储能字段在 V2 中的所有权与迁移合同 r1

日期：2026-10-01  
状态：显式迁移合同已实现并通过定向测试；B1 整体验收仍开放，模型保持 experimental / hold。

## 代码审计事实

- V1 的 GreenhouseState.thermal_storage_temperature_c 由 legacy physics 和热储能观测器使用；实验性 typed updater 也以它作为独立慢热库存。
- V2 PhysicalState.from_legacy 曾原样携带该字段；V2 CentralConservationSolver.validate_state 只检查其绝对零度边界，advance 不更新它；V2 flux generators 没有以该字段作为一个热节点。
- 因而将此字段直接带入 V2 步进会保留一个看似活动、实则不由 V2 通量积分的温度状态。它不能自动等同于 V2 的 structure 节点，也不能依据字段名假设其容量或物理组成。

## 当前合同

1. PhysicalState 仍保留 thermal_storage_temperature_c，以便 V1 状态投影/无拓扑转换兼容；其注释将该字段标为 V1 compatibility payload。
2. V2 中央求解器在状态预检时拒绝任何非空 legacy 字段，错误要求将状态明确映射到 thermal_node_temperatures_c 中由拓扑拥有的节点并清空旧字段。V2Runtime 在推进执行器或通量模块前执行该预检。
3. V1StateCompatibilityAdapter.to_v2 若带有明确 topology，且输入有热储能状态，要求 thermal_storage_node 参数。目标节点必须是拓扑内部热节点（有明确正容量）、不得是 indoor_air；与同名已初始化节点冲突时拒绝。映射成功后写入目标节点、清空 legacy 字段，并在 diagnostics 记录目标节点与显式映射策略。
4. 不带 topology 的纯转换仍可保留旧字段供状态往返，但此状态不能直接进入 V2 求解器。
5. V1 默认 physics 和其 thermal storage 计算没有变化；这是 V2 边界和适配器的显式合同，不是把 Greenhouses/GreenLight 的结构状态强行等同于该旧字段。

## 验证

定向测试覆盖：映射缺失时拒绝、映射到无容量节点拒绝、映射与已存在节点温度冲突拒绝、显式映射后 solver preflight 接受、未映射 legacy 字段在 solver 中拒绝、runtime 预检在执行器/通量组件调用前拒绝。主要测试位于 tests/test_v2_config_and_v1_adapter.py、tests/test_v2_conservation_kernel.py 和 tests/test_v2_runtime_and_snapshot.py。

该合同不意味着任意 legacy 储热变量都与用户指定的 V2 目标节点物理等价。映射目标与其热容量、边界通量仍须由具体配置注册，保持 candidate/experimental，并在相应运行中验证。
