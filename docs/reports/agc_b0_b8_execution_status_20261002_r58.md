# AGC 玻璃温室 B0–B8 执行状态增补 r58

日期：2026-10-02。承接 r57；细化 B1 集成闭包中作物状态字段的模型适用性，并刷新当前工作区基线快照。

## 闭包 finding 的适用性标记

- 在 18 个团队/时间窗配置中，当前活动作物组件为 GreenLight Vanthoor Chapter 9 方程的本地候选移植版。该模型显式推进 CH2O 缓冲/叶/茎/果状态、LAI、温度记忆和采收量；`crop_biomass_kg_m2` 属于仓库另一种低阶作物模型的状态，不被该活动组件消费。
- 集成审计现在将该字段标为 `inactive_for_selected_crop_model`，但其原始状态仍保留 `unknown`；没有从底层闭包删除 finding，也没有降低 `review_required` 状态。18 个运行各有 1 条此类兼容字段标记。
- 其余未知项继续按活动配置的未决项报告。几何、传感器/执行器证据、表面凝结参数及根区初始水量仍不能由当前来源证明，不能用该适用性修正掩盖。

机器结果：`docs/results/agc_b1_integrated_configuration_edge_audit_20261002_r3_current_candidate.json`；可读报告：`docs/reports/agc_b1_integrated_configuration_edge_audit_20261002_r3_current_candidate.md`。18/18 精确指纹匹配、拓扑与状态结构完整；闭包仍为 18/18 `review_required`。

## 验证与 B0 快照

- B1 expected-edge、集成闭包、六队边图、V1 回放、检查点完整性及数值收敛相关回归：**24 passed**。
- 最新当前工作区哈希快照：`docs/results/agc_b0_current_snapshot_20261002_r106.json`；731 个源/测试/实验文件纳入清单，发布数据 24/24 哈希匹配。
- 本轮只调整审计适用性注释和证据清单；没有修改物理方程、AGC 原始数据、V1 基线或模型晋级状态。

## 状态边界

B0–B8 全目标继续开放。上述证据加强了活动状态与兼容状态的区分，但不构成完整作物/根区建模或预测验证。模型仍为 `experimental`，`promotion_status=hold`。
