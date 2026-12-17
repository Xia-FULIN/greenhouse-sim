# B1 绝对零度状态边界复核 r2

日期：2026-10-05  
状态：该数值边界已在当前 V2 中央求解器实现；V2 运行器初态预检覆盖已补测。B1 整体仍为 `acceptance_open`。

## 审计结论

2026-10-01 的 r1 报告记录“V2 接受有限负开尔文温度”。该结论曾由当时的最小复现支持，但不再描述当前工作区：当前中央求解器在初始状态检查和积分后都拒绝 `T_C <= -273.15`，且抛出含边界诊断的 `StateBoundaryError`。不能把 r1 当作当前运行时状态。

当前状态链在执行器和通量插件运行前调用 `audit_v2_run_closure`，后者调用求解器 `validate_state`。本次新增的运行器测试用计数器确认初始温度位于绝对零度时，两类插件调用次数都为 0。求解器测试还覆盖空气/玻璃初态、积分跨界诊断及严格高于绝对零度的合法边界。

## 事实、解释与边界

- **源码事实：** 绝对零度阈值为 `-273.15 °C`；初态所有热节点及已知 pipe/legacy storage 温度参与检查；积分后的每个热节点也被检查。越界不会被静默截断。
- **测试事实：** `tests/test_v2_conservation_kernel.py` 与 `tests/test_v2_runtime_and_snapshot.py` 定向运行结果为 `74 passed`；新增运行器检查断言非法初态不会调用 actuator stepper 或 flux generator。
- **解释：** 这关闭了一个求解器状态可行性软件缺口，不证明其他数值稳定性、步长收敛、候选物理方程或 AGC 参数正确。
- **模型边界：** V1 路径未因本审计而改变；全局状态仍为 `experimental / hold`。

## 证据定位

- `greenhouse_digital_twin/climate/conservation_solver.py`：阈值、初态检查和积分后检查。
- `greenhouse_digital_twin/audit/v2_run_closure.py` 与 `greenhouse_digital_twin/core/v2_runtime.py`：运行器在事件/执行器/通量工作前执行状态预检。
- `tests/test_v2_conservation_kernel.py`：求解器边界测试。
- `tests/test_v2_runtime_and_snapshot.py`：运行器插件零调用预检测试。
- 旧审计保留：[r1](agc_b1_absolute_zero_boundary_gap_20261001_r1.md)。

本审计只处理绝对零度可行性；固定步长收敛、长时间漂移和完整目标拓扑仍须分别验收。
