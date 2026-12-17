# B1 管温双重状态表示不变量审计 r1

日期：2026-10-01  
状态：已修复并通过定向回归测试；B1 整体验收仍开放，模型仍为 experimental / hold。

## 发现与代码证据

V2 PhysicalState 同时有兼容字段 pipe_temperature_c 和通用温度节点 thermal_node_temperatures_c["pipe"]。CentralConservationSolver.advance 以热节点图计算管节点状态，并在更新结果中将 pipe_temperature_c 重新赋为该节点温度。此前 PhysicalState.__post_init__ 强制了 indoor_air 与 air_temperature_c 一致，却没有相应管温不变量。

因此若同一状态同时携带 pipe_temperature_c=35°C 和节点 pipe=18°C，零通量步进也会把兼容字段重置到节点值。这是冗余状态表示造成的静默状态跳变，不是热力学过程。该推断直接来自更新赋值路径；新测试通过构造边界拒绝该状态，而不是把伪状态送入运行。

## 修复

- 当 pipe_temperature_c 和热节点 pipe 都非空时，PhysicalState 要求数值完全一致；不一致立即 ValueError，不自动选择其中一个，也不裁剪/修复。
- 当管节点尚未初始化、只有兼容/测得管温时仍允许构造，以支持 initialize_hydronic_pipe_state 的既有初始化顺序。
- PhysicalState.from_dict 通过相同构造合同，篡改或不一致快照会被拒绝。

## 验证边界

回归测试覆盖：双字段冲突被拒、相同双字段可用、管节点未初始化时的兼容管温仍可用、恢复 payload 的不一致被拒。相关测试位于 tests/test_v2_conservation_kernel.py。该修复只关闭这一别名不变量，不证明所有状态唯一所有权、全配置守恒或预测验证已通过。

thermal_storage_temperature_c 是另一个 V1/低阶结构状态字段，不是管温别名，也不由本修复处理。需另行确认它在 V2 中只作为兼容保留还是参与活动热容量/通量；在确认前不能把它视作中央 V2 solver 正在积分的节点。
