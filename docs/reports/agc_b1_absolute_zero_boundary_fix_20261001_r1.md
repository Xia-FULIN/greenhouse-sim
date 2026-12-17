# B1 温度绝对零度边界缺陷修复记录

日期：2026-10-01  
状态：单项缺陷已修复并有回归测试；B1 整体验收仍开放；模型仍为 `experimental / hold`。

## 原始发现

早期审计在 B7 运行期间用合成探针复现：中央求解器可接受并返回低于 `−273.15 °C` 的有限温度。该记录 [`agc_b1_absolute_zero_boundary_gap_20261001_r1.json`](../results/agc_b1_absolute_zero_boundary_gap_20261001_r1.json) 准确描述了审计时的旧源码，但不是当前源码状态。

## 当前实现

- `CentralConservationSolver.validate_state` 拒绝初始热节点、空气、管道及热储能别名达到或低于 `−273.15 °C`。
- 积分后的热节点达到或越过该边界时抛出 `StateBoundaryError`，诊断包含节点、前后温度、净热流、热容量和步长。
- 不对不物理温度进行截断或静默修复。

## 回归验证与边界

`tests/test_v2_conservation_kernel.py` 覆盖无效初态、积分跨界和严格高于边界的有效温度。合成探针只证明边界拒绝逻辑，不代表 AGC 运行工况。

这项修复不覆盖所有状态域的物理边界，也不证明全配置数值稳定、守恒、V1/V2 预测一致或自由运行预测通过。B1 acceptance matrix 仍须继续。
