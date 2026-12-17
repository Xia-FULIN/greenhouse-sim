# AGC 玻璃温室 B0/B1 证据刷新 r2

日期：2026-10-01  
状态：B0 `partial`；B1 `acceptance_open`；模型 `experimental`；晋级 `hold`。

## 本次新增证据

1. **RH 边界**：V2 中央求解器使用配置的大气压和湿含量换算检查初态/积分后空气 RH；默认上限 105%，越界 fail closed 并报告温度、湿含量、RH、压力，不裁剪水库存。重现审计为[RH 边界结果 r1](../results/agc_b1_air_relative_humidity_boundary_20261001_r1.json)。输入全为合成边界探针，不是 AGC RH 精度或模型验证。
2. **当前源通量图**：无雾化基线和显式假设雾化 `5 s/min` 分别重算为 18 个配置运行、各 90 类唯一 ledger edge；与目标结构规格分别核对。[基线图 r7](../results/agc_b1_multidomain_edge_graph_20261001_r7_baseline_current.json)、[基线 expected-edge r8](../results/agc_b1_expected_edge_spec_audit_20261001_r8_baseline_current.json)、[雾化图 r11](../results/agc_b1_multidomain_edge_graph_20261001_r11_fogging_current.json)、[雾化子集规格审计 r18](../results/agc_b1_expected_edge_spec_audit_20261001_r18_fogging_current.json)。基线规格计数：64 条非零、1 条仅零值、3 条条件边在本场景未证激活、0 条未登记。雾化文件是 3 条目标子图的 subset-only 审计，其余 87 条边明确在本次规格范围外，不应解释成整个模型只有三条边。
3. **多域记账闭合**：显式雾化假设下 18 个运行、5,400 个子步通过本次 thermal/dry-air/water/CO₂/phase ledger closure；最大热率残差约 `3.55e-10 W m-2`，内部热/水/CO₂边抵消为零，雾化潜热配对残差为零。[closure r12](../results/agc_b1_multidomain_flux_closure_20261001_r12_fogging_current.json)。这是指定实现和配置的记账一致性，不证明模型方程充分、实际雾化剂量或环境响应已验证。
4. **证据对账**：[reconciliation r13](../results/agc_b1_activation_evidence_reconciliation_20261001_r13_fogging_current.json)保持历史实测执行器回放标签不变；雾化排液只在显式合成脉冲情景中为正；`AGC_action_response_validated=false`。
5. **接口设计**：[B1 接口设计 r1](../design/agc_b1_interface_design_20261001_r1.md)冻结当前 V2 契约并定义控制—物理链、观测—估计链、设备插件边界、通量守恒合同、四类运行模式及配置级验收。它是设计基线，不是接口逐项验收通过报告。

## 回归检查

- RH/中央求解器、配置序列化、多节点边界定向测试：`112 passed`。
- 当前源雾化与基础激活/expected-edge 对账测试：`13 passed`。
- B8 capture-builder 单元测试：`8 passed`；B8 gate 非 pointer 语义测试：`3 passed`。捕获器修改后旧 current pointer 的源哈希暂时过期是预期状态，须在创建新不可变 capture 后复跑完整 gate。
- 未运行全仓测试；不将以上分组结果表述成全仓通过。

## B0 仍开放

本轮未消除发布字段权限/语义缺项、官方文档版本冲突、缺少逐条 available-time、参数初始化/fallback provenance 缺口和配置级未知几何/设备参数。发布数据文件不修改；V1 默认路径不切换。B0 状态仍为 `partial`。

## B1 仍开放

边图、closure、RH 状态边界和接口设计仅覆盖所列配置/测试。所有目标组合仍需配置 manifest、节点容量/初值来源、执行器动作覆盖、全状态边界与长时/步长稳定性、快照分段一致及同边界 V1/V2 差异分解。工程闭合不能替代独立留出预测。B1 状态仍为 `acceptance_open`。

