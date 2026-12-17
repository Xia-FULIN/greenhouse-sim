# V2 B1：PhysicalState 嵌套不可变性修正（2026-09-18）

## 发现

`PhysicalState` 是 `frozen=True` dataclass，但其热节点温度、各节点空气/水/CO₂库存、表面水膜库存和诊断字段此前直接保留调用方传入的 dict/list。外部原地修改这些对象会在不调用求解器的情况下改变权威状态；若发生在检查点创建后，还会破坏“检查点代表固定时刻状态”及恢复确定性的前提。

这属于状态所有权与可复现性缺陷，不是物理方程缺陷。与 V2 以 `PhysicalState` 为权威状态、并将拓扑/组件配置固定进检查点的设计一致，Greenhouses 组件/流边界与 GreenLight 状态/求解器分层仅提供架构参考；本修正不移植上游代码或参数，也不改变 V1 默认路径。

## 修正

- 构造 `PhysicalState` 时递归冻结所有嵌套映射与序列，并与调用方提供的容器断开别名。
- `to_dict()` 显式生成可 JSON 序列化副本，不再依赖 `dataclasses.asdict()` 深复制只读映射。
- V2 snapshot JSON 往返恢复后保持字段一致。

## 验证与限制

- 测试确认更改构造前的源字典不会改写状态；状态的热节点/诊断映射及嵌套序列不可原地修改。
- `tests/test_v2_runtime_and_snapshot.py` 与 `tests/test_v2a_contracts.py`：60 项通过。
- 该检查只证明状态容器的所有权/序列化契约，不证明物理模型、参数、AGC 预测或完整 B1 验收通过。
- 模型状态保持 `experimental`，晋级状态保持 `hold`。
