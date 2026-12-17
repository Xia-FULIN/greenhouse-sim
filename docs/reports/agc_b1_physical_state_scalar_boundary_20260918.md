# B1 V2 物理状态标量边界校验补充

## 发现

`PhysicalState` 原先校验了空气温度、PAR、节点温度映射、空气/水/CO₂库存及部分作物碳池，但若干可选标量状态可携带 NaN、无穷值或不合理负值进入 V2：管路温度、聚合热储能温度、LAI 和作物生物量。中央更新器只会在相关通量被使用时发现部分异常，故初态和未激活状态可能逃过及时拒绝。

## 修正

- 已知的管路温度、热储能温度、LAI、生物量均必须是有限数值。
- LAI 与生物量必须非负；缺失仍用 `None` 表示，不作零填充。
- 仅收紧 V2 `PhysicalState` 契约；不改变 V1 `GreenhouseState` 语义、物理方程、参数、默认运行路径或历史输出。
- 新测试逐项覆盖 NaN、无穷值与负 LAI/生物量。

## 验证与边界

定向验证：`test_v2a_contracts.py`、`test_v2_config_and_v1_adapter.py`、`test_v2_conservation_kernel.py`，**79 passed**。全量测试：**443 passed in 68.69s**。

这只证明状态边界拒绝规则及相关回归测试通过，不证明完整 B1/B3 节点拓扑、方程正确性、AGC 隐状态可辨识或自由运行预测性能。模型仍为 `experimental`，`promotion_status=hold`。
