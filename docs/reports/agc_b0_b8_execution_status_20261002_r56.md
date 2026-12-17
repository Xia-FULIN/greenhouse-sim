# AGC 玻璃温室 B0–B8 执行状态增补 r56

日期：2026-10-02。承接 r55；刷新当前源码下的多域通量边图、expected-edge 对照与集成配置闭包审计。

## 当前候选拓扑审计

- 当前边图覆盖六团队 × 三个共享时间窗，共 18 次运行、90 条唯一边：`docs/results/agc_b1_multidomain_edge_graph_20261002_r2_current_candidate.json`，对应报告位于 `docs/reports/agc_b1_multidomain_edge_graph_20261002_r2_current_candidate.md`。
- Expected-edge 审计：61 条边观测到非零通量，1 条仅观测到零通量，3 条因缺少独立激活证据而保持 `not_observed_activation_unproven`；这些未观察边没有被自动判为缺陷或通过。机器结果：`docs/results/agc_b1_expected_edge_spec_audit_20261002_r2_current_candidate.json`。
- 集成审计按完全相同的团队、时间窗、配置指纹和区间连接 18 个闭包运行，18/18 指纹匹配。拓扑结构和状态字段结构均完整；但运行闭包状态全部为 `review_required`，且仍有 unknown/prior/scenario findings。机器结果：`docs/results/agc_b1_integrated_configuration_edge_audit_20261002_r2_current_candidate.json`。

## 修复的审计指纹偏差

最初的集成审计尝试在精确指纹连接时失败。逐项核对发现，实际 pilot runner 在配置注册表中额外记录了三个凝结情景字段，而审计重建器未附加这三个默认值：`cold_canopy_floor_offset_c=0.0`、`canopy_condensation_coefficient=null`、`floor_condensation_coefficient=null`。集成审计现在显式镜像这些默认配置，并由 18/18 精确指纹匹配及回归测试验证；未放宽或绕过指纹校验。

## 验证与证据边界

当前边图、expected-edge、集成审计、V1 冻结回放和检查点完整性相关测试：**19 passed**。

这些结果证明当前配置下的接口/边覆盖可审计、审计对象精确对齐；不证明 expected-edge 规格已穷尽真实物理路径，也不证明闭包 findings 已关闭、AGC 隐状态已辨识或自由运行预测有效。模型仍为 `experimental`，晋级仍为 `hold`。
