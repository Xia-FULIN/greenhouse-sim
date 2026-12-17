# B7 自由运行内部步长选择审计（2026-10-01）

## 决策

本次六团队、多起点端到端自由运行筛查继续使用其已固定的 1 秒内部步长，不在运行中改为 5 秒。现有 5 秒证据不足以证明“预测执行器自由运行”在六队、24 小时尺度下与 1 秒结果满足预注册的全状态收敛容差。该判断只针对数值证据，不表示 1 秒已被证明是所有 AGC 情景的必要或最优步长。

## 证据与边界

| 证据 | 已验证的范围 | 不能支持的推断 |
|---|---|---|
| `agc_b1_fixed_five_second_full_day_20260919.json` | 六队各 288 个五分钟区间、5 秒子步的整日运行完成；无自适应重试；输入是未来实测天气和**回放实测执行器** | 不能证明由候选控制器生成执行器的端到端自由运行在 5 秒下稳定或与 1 秒收敛 |
| `agc_b1_fixed_seven_second_full_day_20260919.json` | 六队的 7 秒固定步长整日边界筛查；验收记录指出并非所有失败都满足明确 positivity-boundary 归类 | 不能作为 7 秒可接受的全状态收敛证据 |
| `v2_b1_multinode_stability_matrix_current_r3.json` | 15 个合成先验/梯度情景，0.25–20 秒步长，1 小时范围；矩阵明确报告仅 0.5 秒完成全部情景，且不能支持普适的 1 秒或更大步长安全性 | 不能外推到 AGC 自由运行的 24 小时轨迹 |
| `agc_b1_multinode_full_day_convergence_20260919.json` | 六队完整日、多节点组件的 10/20 秒对比 | `all_team_checks_pass=false`，且列明尚需更多天气/执行器条件和独立留出；不支持粗步长晋级 |

当前 B7 检查点指纹为 `2c4c7c7608c90be40fe2c7b98b2f6e2c8adfe642406369fb73fd2a6a4de7a135`，捕获时为 5/24 episode，进程仍在运行。它使用候选控制器与执行器动态，而非未来实测执行器替代。检查点 SHA-256：`da4c90f869745223e336f7fc0777ff6843584a53409039ffc8850fd362c78ca4`。此处是运行状态快照，不是预测验证结论。

## 后续步长提速门槛

若需要缩短剩余筛查时间，应在同一组至少覆盖日夜、窗/幕动作和明显通风/供热切换的 24 小时窗口上配对运行 1 秒与候选粗步长；保持控制器、参数、初值、扰动可用时序、执行器模型和随机状态不变。事先规定温度、湿度比/水库存、CO₂库存、冠层/表面/管路状态、积分通量和控制切换的比较容差，并要求两者均无状态边界错误、非有限值或物理守恒残差退化。只有该配对检验通过，才考虑为后续独立筛查建立新的配置与运行指纹；不能把该结果追溯性地用于替换当前 1 秒结果。

## 来源指纹

- `docs/results/agc_b1_fixed_five_second_full_day_20260919.json`: `639cb7027ae164cf433c2de1e863b6be010776b81e2b0f8ef8feb525bb16365c`
- `docs/results/agc_b1_fixed_seven_second_full_day_20260919.json`: `491cf09e404cb47985a32d067655394af007fad3f955ec42d59aa6cb9db0b548`
- `docs/results/agc_b1_multinode_full_day_convergence_20260919.json`: `3b340b79e22c8fdf9fc63f0f323bfab8b9bdb86ca1426244d193d6ed2af39e00`
- `docs/results/v2_b1_multinode_stability_matrix_current_r3.json`: `756192807cc8c22bf1eeed9db2c65e597b003421f74799bdc1248e49032c1ce3`
- `docs/results/agc_v2_b7_multi_origin_free_run_20260930_r1.json.checkpoint.json`: `da4c90f869745223e336f7fc0777ff6843584a53409039ffc8850fd362c78ca4`

模型状态维持 `experimental`，晋级状态维持 `hold`。
