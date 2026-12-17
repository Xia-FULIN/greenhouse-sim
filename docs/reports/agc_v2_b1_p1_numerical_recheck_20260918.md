# V2 B1/P1 固定步长数值复核（2026-09-18）

## 结论

集中复核覆盖中央守恒求解器、V2 子步运行时/快照、多节点热通量、共享通风及其集成敏感性实验。相关测试 **98 项通过**。这说明所测接口、账本与异常拒绝路径可复现，不代表 AGC 参数校准、自由运行预测通过或多节点隐藏状态已辨识。

## 结果

- 单热节点解析弛豫：10/15/30/60 s 子步的解析温度绝对误差约为 0.000309/0.000463/0.000923/0.001833 °C；步长细化时误差下降。仅为合成线性系统的 Euler 数值检查。
- 多节点热湿/CO₂合成案例：0.25–4 s 受测步长完成；5/10 s 因 CO₂库存越界被显式拒绝，20 s 因水汽库存越界被拒绝。该阈值只适用于报告中的一个合成工况，不是通用安全步长。
- P1 集成案例（多节点热网络、共享空气流、短波、蒸腾和作物过程）：2/1/0.5/0.25 s 完成，10/5 s 因 CO₂库存负值保护而拒绝。完成案例热、水、CO₂边界账本闭合，状态差异随步长细化而减小；最细结果只是本场景数值参照，不是解析真值。

## 可复跑结果

- `docs/results/v2_b1_fixed_step_convergence_20260918.json`
- `docs/results/v2_b1_coupled_multinode_timestep_20260918_condensate_ledger_r2.json`
- `docs/results/v2_p1_integrated_timestep_20260918.json`
- 测试：`tests/test_v2_conservation_kernel.py`、`tests/test_v2_runtime_and_snapshot.py`、`tests/test_v2_composite_flux_generator.py`、`tests/test_v2_p1_integrated_timestep.py`、`tests/test_v2_multinode_thermal_flux.py`、`tests/test_v2_shared_ventilation_flux.py`、`tests/test_v2_b1_timestep_convergence.py`、`tests/test_v2_b1_multinode_timestep.py`。

## 重跑产物保护审计

原实验入口曾固定写入带 2026-09-17 日期的结果名。本次执行发现并修正入口，使后续输出写入 2026-09-18 新文件，不再覆盖 9 月 17 日的结果路径。两份无运行时间字段的结果与新运行 JSON 完整相同，并已恢复为同一内容；单节点结果只有 `created_at` 不同。单节点原结果的冻结 SHA-256（由 `agc_b1_compatibility_audit_20260917.json` 记录）与当前旧路径文件不匹配，因此**不能声称其字节级原件已恢复**；原数值字段一致，恢复其精确时间戳/原字节目前没有仓库内证据。该差异应保留在后续基线审计中，不得静默改写既有哈希记录。

模型继续标记 `experimental`，晋级保持 `hold`；V1 默认路径未参与这些 P1 数值运行。
