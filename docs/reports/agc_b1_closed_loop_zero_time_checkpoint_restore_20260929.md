# B1 无时间推进的闭环检查点恢复

日期：2026-09-29
模型状态：`experimental`；晋级状态：`hold`

## 工程问题

闭环运行从 checkpoint 恢复时，能否先恢复控制器/估计器内部状态，再直接用下一控制边界可用的信息做新决策，而不必先把上一个 held command 和 disturbance 多推进一个区间？

## 实现

- `V2Runtime.validate_checkpoint(snapshot)` 统一核验 topology、configuration、内部步长、runtime fingerprint 和序列化状态的 closure fingerprint；只校验，不积分或更改物理状态。
- `V2ClosedLoopRuntime.restore_checkpoint(snapshot)` 在上述物理合同和闭环配置/模式合同都通过后，恢复气候计算机状态、EKF 协方差、已消费观测身份、修正账本、闭环步数及传感器响应记忆；它不改变仿真时间、不执行执行器或 FluxGenerator，也不调用 solver。
- 调用者随后以 `snapshot.state` 为当前状态，并将快照的 realized actuators、observation queue 和 random state 带入下一次 `step`。`resume(snapshot, end_time)` 旧接口仍保留原有含义：按 held command/disturbance 立即继续积分。
- 闭环 `resume` 改为复用零时间恢复合同；恢复或推进出错时回滚闭环控制/估计器状态，保持原有失败原子性。

## 架构依据与采用状态

- 本地状态所有权和时间语义为强制约束：检查点必须同时恢复物理边界状态和闭环内部状态，但验证操作本身不得推进时间；未知/未到达观测仍按现有 availability contract 过滤。
- Greenhouses-Library 的组件/端口边界支持物理组件不拥有中央状态写权；GreenLight 将模型组合与求解器边界分离。两者都是候选架构参考，均不能证明 AGC 的控制算法、测量可用时间或本地状态估计有效。
- 本地采用状态：接口为 `experimental`。提升前还需在含真实活动配置的六队恢复、含 EKF 的无推进恢复、以及跨进程/独立进程序列化运行中扩展测试。此处不是物理模型或预测模型晋级。

## 验证

- 新的闭环边界测试：未恢复分支与 checkpoint 恢复分支在下一个控制周期的 surrogate decision、受约束命令、`PhysicalState`、实际执行器、子步 `FluxBundle`、观察队列和资源累计逐项相同。
- `tests/test_v2_closed_loop_runtime.py` 与 `tests/test_v2_runtime_and_snapshot.py`：41 项通过。
- `tests/test_v2_b7_free_run_agc_pilot.py`：10 项通过，含前一轮的 B7 运行对象重建与 held-input continuation。
- 全仓测试在临时补齐 `openpyxl` 后完成：846 项通过、3 项失败。失败包括一项 B0 测试硬编码旧的 `source_version` 覆盖数 85（当前重新计算为 96，测试期望已更新并单独复跑通过），以及两项 B1 雾化证据重连测试因其引用的历史边图/闭合产物所嵌源哈希过时而拒绝运行。未覆盖或改写这些历史产物；需另行生成新的版本化 B1 证据后再重跑这两项。全仓测试未在期望数更新后再次完整运行。
- 所有通过测试只证明软件恢复合同，不是数据预测验证。

## 复跑

```text
uv run --with pytest --with tzdata python -m pytest tests/test_v2_closed_loop_runtime.py tests/test_v2_runtime_and_snapshot.py -q
41 passed in 0.92s

uv run --with pytest --with tzdata python -m pytest tests/test_v2_b7_free_run_agc_pilot.py -q
10 passed in 55.05s
```
