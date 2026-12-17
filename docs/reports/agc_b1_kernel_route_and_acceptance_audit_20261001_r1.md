# B1 内核路径与验收现状核对（2026-10-01）

## 结论

不能把“V2 中央状态内核尚未建立”作为当前工作区事实。仓库已有独立的 `V2UnifiedGreenhouseModel → V2Runtime → FluxGenerator → CentralConservationSolver.advance → PhysicalState` 路径及相应多步长、守恒和恢复测试。与此同时，V1 兼容门面仍然存在并调用 `GreenhouseSimulator.step`，其中逐子步使用旧 `update_climate_state`。因此准确描述是：**V2 内核已实现为显式候选运行路径；V1 仍为兼容/基线路径；目标配置级闭合、物理边界和数据预测验收仍未完成。**

## 直接源码证据

- `greenhouse_digital_twin/core/unified.py` 将 `UnifiedGreenhouseModel` 明确描述为 V1 compatibility facade；`step` 调用规则控制器和 `self.simulator.step(...)`。
- `greenhouse_digital_twin/core/simulator.py` 的 V1 `GreenhouseSimulator.step` 在子步中调用 `update_climate_state(...)`。
- `greenhouse_digital_twin/core/v2_unified.py` 将 V2 门面绑定到显式 V2 runner，声明不持有第二份状态；step 路由到 actuator-replay 或 closed-loop runner。
- `greenhouse_digital_twin/core/v2_runtime.py` 的 `step_interval` 固定切分子步、计算 typed flux bundle，并调用中央 solver 更新 `PhysicalState`；该路径不调用 V1 updater。
- `greenhouse_digital_twin/climate/conservation_solver.py` 已按拓扑节点汇总热通量并推进节点温度；目前只拒绝非有限温度，未拒绝低于绝对零度的有限温度。该缺口由 [绝对零度边界审计](agc_b1_absolute_zero_boundary_gap_20261001_r1.md) 单独复现。

## 本轮验证

运行以下定向测试：

```text
python -m pytest -q \
  tests/test_v2_b1_timestep_convergence.py \
  tests/test_v2_b1_multinode_timestep.py \
  tests/test_v2_b1_candidate_composition_checkpoint.py \
  tests/test_v2_runtime_and_snapshot.py \
  tests/test_v2_conservation_kernel.py
```

结果：**64 passed in 37.38s**。此前本轮另行运行的守恒/快照/共享通风/多节点测试为 **129 passed in 0.95s**。这些结果证明被测软件合同通过，不证明完整 AGC 拓扑、所有活动参数、目标物理过程或留出预测已通过验收。

## 当前限制与下一步

目标候选仍需逐配置核验完整节点、容量、初始化来源、全部 source→target 通量和激活条件；还需压力/故障矩阵、严格状态边界及连续—分段全快照等价。B7 多起点自由运行仍在进行，捕获时 11/24 个起点已完成，PID 4380 仍运行且最终结果尚不存在。为避免影响该运行的源指纹与恢复，**本审计未修改运行时源码**；绝对零度修复待该运行结果固定后实施。

状态保持：`model_status=experimental`，`promotion_status=hold`；B1 接受状态仍为 `acceptance_open`，总体目标 B0–B8 未完成。

机器可读明细见 [审计 JSON](../results/agc_b1_kernel_route_and_acceptance_audit_20261001_r1.json)。
