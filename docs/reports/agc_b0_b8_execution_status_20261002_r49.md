# AGC 玻璃温室 B0–B8 执行状态增补 r49

日期：2026-10-02。承接 r48；本轮重读完整目标规格，检查原 R2 长跑句柄、checkpoint 与源码状态。目标仍是完整 B0–B8，不以当前阶段结果缩小验收范围。

## B1 第二日长跑状态

- R2 会话 54844 及 runner/3 个 worker 仍活动；worker 连续采样均有 CPU 增长、内存稳定。没有终止或重启该实验，也没有修改参与 checkpoint 签名的源文件。
- 当前仍为 6/12 个 checkpoint。已完成 TomatoNuts、MuGrow、AgriFusion 的 0.5 s 和 1.0 s 两种步长；每个 288/288 区间，完整性审计通过。Reference、Ideas、Trigger 的两个步长尚未落盘。
- 基于已完成三队的同时间戳轨迹作临时端点差异分析（每队 288 个匹配端点）：

| Team | 全部 8 个热节点最大绝对温差 | 主空气温度 RMSE 差 | 主空气湿度比最大差 kg/kg | CO₂最大差 ppm | 最大通量闭合残差，0.5 s / 1.0 s |
|---|---:|---:|---:|---:|---:|
| TomatoNuts | 0.01250 °C | 0.00345 °C | 6.9413e-6 | 0.05127 | 4.5415e-9 / 2.2991e-9 |
| MuGrow | 0.03119 °C | 0.00742 °C | 2.4532e-5 | 0.02647 | 4.4619e-9 / 2.4321e-9 |
| AgriFusion | 0.02947 °C | 0.00723 °C | 1.6166e-5 | 0.02981 | 4.5444e-9 / 2.0997e-9 |

这些是当前参数与实测天气/执行器回放下的**局部数值步长敏感性证据**，不是自由运行预测、参数辨识或模型有效性验证；六队矩阵完成前不作全局收敛判断。通量闭合残差只证明实现的账本在当前运行下闭合，不证明方程边界充分。

## 当前代码测试

按仓库测试导入约定设置 `PYTHONPATH` 后：

- `tests/test_v2_conservation_kernel.py` + `tests/test_b1_second_day_checkpoint_integrity_audit.py`：50 passed。
- `tests/test_v2_shared_ventilation_flux.py`、`tests/test_v2_multinode_thermal_flux.py`、`tests/test_v2_b1_multinode_timestep.py`、`tests/test_v2_b1_timestep_convergence.py`：74 passed。

以上为软件合同/数值实现测试，不代表 AGC 隐状态可辨识或模型预测能力通过。

## 待办及证据边界

- R2 完成后，重新执行全矩阵 checkpoint 完整性审计与六队双步长对照；不得将 r1 中断结果并入 r2。
- R2 完成后修复 `invalid_start_state_actuator_only_row_count` 的作用域语义，保留数据集级与所选窗口级两个明确字段，并为迁移加回归测试。活动期间不碰签名源文件。
- 当前全局 `model_status=experimental`、`promotion_status=hold`。B0–B8 仍未完成；本文不声称自由运行验证通过。
