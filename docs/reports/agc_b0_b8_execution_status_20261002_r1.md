# AGC 玻璃温室数字孪生 B0–B8 阶段账本 r1

日期：2026-10-02  
目的：把当前可核验阶段证据与未关闭门槛并列，避免将“存在代码/报告”误写为阶段完成。此账本是审计索引，不改变任何模型状态或晋级门槛。

## 阶段状态

| 阶段 | 当前证据支持的状态 | 未关闭的关键门槛 | 主要证据 |
|---|---|---|---|
| B0 基线与语义 | `partial`。r67 收录 710 个运行/测试/实验/工具源文件，24/24 发布数据与 manifest 匹配；全仓 977 项通过发生在最近改动前；当前有明确分组的定向结果，修改后尚未重跑全仓。 | 文档冲突仍需官方/用户确认；有效通风几何和设备面积仍缺；部分字段权限、时间与面积语义未定。 | [B0 r67](agc_b0_current_snapshot_20261002_r67.md)、[机器快照](../results/agc_b0_current_snapshot_20261002_r67.json) |
| B1 守恒内核 | V2 runtime、固定子步中央求解器、typed flux、ledger 与 snapshot/restore 的工程架构已存在；本轮重跑 runtime/snapshot、闭环、V2 合同、多节点通量及 V1 adapter 定向测试 **171 passed**。系统验收仍开放。 | 完整组件组合的长时/多步长收敛、内部热质总账、跨模式 checkpoint 续跑确定性、V1 当前源码冻结对照仍需成套验收。定向工程测试不是 B1 完成或预测验收。 | [B1 内核状态与接口冻结稿](../design/agc_b1_kernel_status_and_interface_freeze_20261001.md) |
| B2 执行器与基础环境 | 执行器模块及资源/时间语义组件存在；累计量复位未知时 fail closed 的合同有定向测试。 | 逐设备实际输出、动作动态/联锁、资源累计区间与完整根区/水路接线仍需跨设备、跨工况验收；未知实测输出不得由模型假造。 | [资源区间语义审计 r4](agc_b2_resource_interval_time_semantics_20260929_r4.md) |
| B3 热湿与作物网络 | 多节点、作物/根区、水膜等候选路径存在；特定窗口的水膜通量账可闭合。 | 水膜触发依赖隐藏表面温差及候选系数；局部守恒不能推出真实凝结。全网络热/水/CO₂闭合和跨条件验证未关闭。 | [实测窗口水膜候选触发审计](agc_b3_surface_film_observed_window_activation_20261001_r1.md)、[水网络候选审计报告](agc_b3_water_network_candidate_audit_20260919.md)、[r1 机器结果](../results/agc_b3_water_network_candidate_audit_20260929_r1.json) |
| B4 气候计算机候选 | 6 团队 × 5 个延迟情景的 shadow replay 可复现，VIP 未被误作策略阈值；定位为透明 `ClimateComputerSurrogate`。 | 无逐记录 available-time；未运行执行器动态或命令响应辨识；不得声称复原 Priva 或控制收益。 | [Shadow replay 复现审计](agc_b4_shadow_controller_replay_20261001_r1.md) |
| B5 分层校准 | 已有敏感性/可辨识性分析与 fail-closed 门禁；2026-09-19 的正式候选筛查无候选通过联合门槛。 | 当前运行源码和冻结留出下仍需重核；不得把 observed-output replay 当自由运行预测，也不得追逐单项指标调参。 | [B5 正式候选门禁复核](agc_b5_formal_candidate_gate_20260919_r1.md) |
| B6 状态估计 | 迟到观测会话、重放、创新/协方差/账本快照校验的合成候选存在；专项测试 16 项通过。 | 不是 AGC 滤波效果或隐藏状态辨识；仍需接入统一观测语义、逐记录可用时间和留出验证，并报告滤波前后及累计校正。 | [B6 迟到观测会话候选 r5](agc_b6_delayed_estimation_session_candidate_20261001_r5.md) |
| B7 完整数字孪生验证 | 新的 1 秒内部步长自由运行筛查目前 4/24 episode 已落盘；覆盖仅 Agrifusion。静态源码闭包哈希覆盖 107/107。 | 等待完整 24 episode；之后仍需连续时间/隔间独立留出、天气可用性情景、设备与物理预测分开、日夜/动作分层及同化运行。当前筛查不等于独立验证。 | [B7 中期摘要 r21](agc_v2_b7_multi_origin_progress_20261002_r21.md)、[源码覆盖审计 r5](agc_b7_source_fingerprint_coverage_20261002_r5.md) |
| B8 虚拟自动控制 | 最新权威门禁捕获 r85 引用当前 B0 r67、B7 检查点 4/24 和同一检查点的源码覆盖审计 r5；`ready=false`，模型 `experimental`、晋级 `hold`。捕获器现校验 checkpoint 路径、SHA-256 与 run fingerprint 一致，避免新旧运行交叉哈希或沿用旧覆盖审计。 | B5–B7 联合就绪前不进入控制收益结论；仍需多天气、参数不确定性、执行器故障/约束下规则基线与 MPC 对照。 | [B8 门禁输入 r85](agc_b8_authoritative_gate_inputs_20261002_r85.md)、[机器捕获](../results/agc_b8_authoritative_gate_inputs_20261002_r85.json) |

## 跨阶段验收判断

- **目标文件起点描述与当前代码存在偏差：** 目标文件写明“常规状态更新仍走 V1 `update_climate_state`、P1 多节点热湿流路尚未闭合”。当前 B1 审计发现这只描述 V1 兼容路径；独立 `V2Runtime → FluxGenerator → CentralConservationSolver` 已存在并执行 `PhysicalState` 更新。应把工作定义为继续补足 B1/B3 组件闭合与系统验收，而不是重建第二套中央内核。该差异已登记供后续规格修订，不修改用户附件原文。
- 代码/接口存在、单元测试通过、局部守恒、历史回放可复现，分别是工程证据；它们不自动证明 AGC 参数可辨识、自由运行预测准确、控制收益或生产安全。
- 官方技术文档版本差异、缺少的几何/设备参数、隐藏温度、传感器可用时刻与执行器实测覆盖仍是证据边界。文献先验保持候选，不能升格为 AGC 校准值。
- 当前全局结论：完整 B0–B8 目标未完成；`model_status=experimental`、`promotion_status=hold`。
- 本次 B7 运行必须在 24/24 完成后做最终检查点哈希/源码覆盖/结果回放审计；本账本不得代替该门槛。
