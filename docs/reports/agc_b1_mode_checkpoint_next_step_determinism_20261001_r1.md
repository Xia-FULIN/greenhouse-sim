# B1 闭环运行模式检查点下一步确定性回归（2026-10-01 r1）

## 问题与修改

B1 要求快照恢复后继续计算与未中断路径一致。现有测试分别覆盖自由运行和同化运行的快照字段/恢复行为，但自由运行重点在禁止恢复后注入实测执行器，同化运行重点在协方差和校正账本恢复；这不足以直接证明恢复后的下一控制步与连续分支逐字段相同。

新增两条合成分支对照：

- `END_TO_END_FREE_RUN`：从同一第一步结果构造 JSON 往返快照；未中断模型继续一步，另一实例在同一边界恢复控制器状态后继续。比较决策、受限命令、物理状态、实现执行器、子步通量、观测队列、随机状态和传感器响应记忆。
- `ASSIMILATED_RUN`：保存已消费观测、EKF 协方差和修正账本；比较未中断与恢复分支的下一步决策、受限命令、物理状态、EKF 更新、协方差、修正账本、子步通量和观测队列。

## 结果

命令：

```text
PYTHONPATH=. uv run pytest -q tests/test_v2_closed_loop_runtime.py -k "free_run_checkpoint_restore_next_step or closed_loop_ekf_uses_current_available_observations"
```

结果：`2 passed, 24 deselected`。测试参数、天气和观测均为合成夹具；它们证明的软件性质是确定性恢复，不是 AGC 状态可观测性、传感器真实性、物理准确度或预测技能。

与已有证据的对应关系：实际执行器回放的一日六团队严格恢复对照见 `agc_b1_six_team_full_day_runtime_snapshot_resume_20261001_r3`；控制器行为回放有既有边界恢复/下一步比较测试；本报告补上自由运行和同化运行的直接下一步分支比较。四种模式证据仍不等于 B1 全部守恒、状态边界、稳定性、V1 基线及 B7 预测验收完成。

全局状态继续为 `experimental/hold`；B1 acceptance 保持开放。
