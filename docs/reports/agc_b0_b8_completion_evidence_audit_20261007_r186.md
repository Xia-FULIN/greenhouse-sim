# B0–B8 完成证据清单审计 r186

本次审计读取 B8 权威捕获 `agc_b8_authoritative_gate_inputs_20261007_r282.json`。B0 新增 4TU 文件下载复查 r10；同时核对了热幕两侧水汽边界的固定上游方程与本地多节点通量实现。

- 4TU r9、r10 两次有界复查中，记录接口均 HTTP 200；Timeseries ZIP 与发布版 README 均 HTTP 503，并返回存储维护信息。大型 Canopy Camera 归档未请求。此为两次采样时点的访问状态，不是永久不可用结论，也不改变文件许可范围仍未知的状态。
- 热幕方程核对：固定版 Greenhouses Library 与 GreenLight 均描述幕下主空气侧凝结到热幕、热幕上侧可向幕上空气蒸发且受下侧凝结量约束；幕上空气到玻璃的凝结是另一条边。本地已有对应通量和守恒测试，因此不新增直接 `top_air → thermal_screen` 凝结边，也不以 RH 越界为理由改变方程或边界。
- 本轮相关定向测试：10 项通过，100 项未选中。最近全仓测试仍为 r281 的 1,385 项通过、0 项失败；该全套结果早于本轮仅涉及证据登记与断言的更新，未在本轮重跑。
- B8：24/24 个 B7 episode；`ready=false`；模型 `experimental`；晋级 `hold`。缺失证据文件 0、无效 JSON 0，但九个批次仍有开放事项；正式预测验收 `not_passed`，完成证明 `false`。
- 本轮没有修改物理方程、运行时模型参数、默认配置或原始数据；隐藏热湿状态与独立留出验证仍未解决。

机器结果：[agc_b0_b8_completion_evidence_audit_20261007_r186.json](../results/agc_b0_b8_completion_evidence_audit_20261007_r186.json)
