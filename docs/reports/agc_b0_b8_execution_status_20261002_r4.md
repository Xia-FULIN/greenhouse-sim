# AGC 玻璃温室数字孪生 B0–B8 阶段账本增补 r4

日期：2026-10-02  
本增补仅更新本轮变化的 B0、B1、B7、B8 证据；B2–B6 状态与未关闭项沿用[阶段账本 r3](agc_b0_b8_execution_status_20261002_r3.md)。

| 阶段 | 当前更新 | 未关闭的门槛 | 证据 |
|---|---|---|---|
| B0 基线与语义 | r70 哈希 710 个运行/测试/实验/工具源文件，发布数据 manifest 24/24 匹配；全仓 pytest 984 项通过（734.97 秒）。 | B0 仍为 `partial`：文档版本冲突、设备有效几何/面积及部分字段语义仍待确认；工程测试不代表模型通过。 | [B0 快照 r70](agc_b0_current_snapshot_20261002_r70.md) |
| B1 守恒内核/V1 对照 | 新增当前工作树六团队 V1 默认观测回放复核：42 个冻结字段，无超容差差异；104 个数值叶差异均处于既定浮点容差内；未写历史基线。B8 捕获器现在可明确绑定当前 V1 审计 JSON 与报告，避免固定引用旧 r14。 | V1 回放一致不代表 V2 等价或命令驱动预测成立。B1 仍需完整组件组合长时/多步长收敛、热湿库存闭合、跨模式恢复确定性和独立系统验收。 | [V1 回放审计 r1](agc_b1_v1_default_replay_current_audit_20261002_r1.md)、[捕获器回归测试](../results/agc_b8_authoritative_gate_inputs_20261002_r89.json) |
| B7 完整数字孪生验证 | 1 秒子步自由运行筛查推进至 7/24；目前覆盖 Agrifusion 与 ideas。源码闭包覆盖 107/107。 | 未覆盖其余团队，也未完成连续时间/隔间独立留出、可用天气情景、预测动作/实测动作分离及日夜/动作分层；结果仍是中期筛查。 | [B7 摘要 r25](agc_v2_b7_multi_origin_progress_20261002_r25.md)、[源码覆盖审计 r9](agc_b7_source_fingerprint_coverage_20261002_r9.md) |
| B8 虚拟自动控制 | r89 绑定 B0 r70、V1 审计 r1、B7 检查点 7/24 及同一检查点的源码覆盖审计；`ready=false`，`model_status=experimental`，`promotion_status=hold`。 | B5–B7 联合验证门槛尚未通过，不进入控制收益结论。 | [B8 捕获 r89](agc_b8_authoritative_gate_inputs_20261002_r89.md) |

## 仍需保留的架构事实与证据边界

- 用户目标文件中的起点描述称“常规状态更新仍走 V1”。当前仓库已有独立 `V2Runtime → FluxGenerator → CentralConservationSolver → PhysicalState` 路径；因此尚未完成的是目标物理网络覆盖和系统验收，不是 V2 中央状态更新器完全不存在。该判断来自当前代码审阅，不改变用户附件原文。
- 984 项测试验证的是当前工程回归；V1 审计只证明当前 V1 默认观测回放与冻结结果在声明容差内一致。两者都不能证明自由运行预测、隐藏状态可辨识、控制收益或生产安全。
- 整体 B0–B8 目标仍未完成；保持 `model_status=experimental`、`promotion_status=hold`。
