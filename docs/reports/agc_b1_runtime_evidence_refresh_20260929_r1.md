# B1 运行源码哈希证据刷新（r1）

日期：2026-09-29
模型状态：`experimental`；`promotion_status=hold`

## 目的与边界

此前雾化证据重连测试所引用的基础/候选边图和多域闭合记录含有较旧的运行源码哈希，因此审计在重连前正确拒绝将其当作当前源码的证据。本次不修改物理方程、设备参数、阈值或历史审计文件；按相同运行矩阵重跑，并创建新版本产物。

## 新鲜运行证据

- 基础实际执行器候选回放边图：18 个运行、87 种边签名，见 [`边图 r7`](../results/agc_b1_multidomain_edge_graph_20260929_r7_baseline.json)。
- 显式假设雾化 5 s/min 的候选边图：18 个运行、87 种边签名，见 [`边图 r6`](../results/agc_b1_multidomain_edge_graph_20260929_r6_fogging_candidate.json)。
- 与之前基础 r6 / 雾化 r5 边图按类别、源/目标、单位、组件、机制、物理域、相变 ID、来源及符号构成的完整签名逐项比较：两组均为 **0 条新增、0 条删除**。本次是源码证据刷新，没有发现运行边拓扑变化。
- 基础 expected-edge 审计 r9：65 条合同中 61 条非零观察、1 条仅零值、3 条未观察激活，未登记运行边为 0。
- 雾化 expected-edge 子集审计 r11：其 3 条子集合同均非零观察；另列出的 84 条边超出该局部子集规格，不能解释成 84 个物理缺陷。
- 雾化假设多域通量闭合 r7：18/18 运行完成，共 5,400 子步；最大热率残差 `3.552639293857851e-10 W/m²`，水、CO₂及内部热/质量交换残差均在审计容差内。
- 激活证据重连 r6：`unresolved_pathways=0`，基础回放标签未被修改；AGC 雾化设备响应仍未被数据验证，正向排液边只在假设情景中得到支持。

## 验证与解释

- 更新后的 B0 元数据测试和 B1 雾化证据重连测试：6 项通过。
- 完整仓库测试：**849 passed in 616.09s**。使用临时 `uv` 环境提供 `pytest`、`tzdata` 和 `openpyxl`；未修改项目依赖声明。
- 两个上游参考继续保持 `candidate`：GreenLight 提供方程/状态溯源，Greenhouses Library 提供组件/流连接类比；本次没有导入其运行代码或默认参数。
- 这些结果说明当前候选运行的通量记录与状态库存账本数值闭合，并且恢复/审计软件测试通过；不证明物理网络无遗漏、不代表 AGC 雾化真实动作、不构成参数校准或自由预测验证。

## 新版本产物

- [`基础边图 r7`](../results/agc_b1_multidomain_edge_graph_20260929_r7_baseline.json)
- [`雾化边图 r6`](../results/agc_b1_multidomain_edge_graph_20260929_r6_fogging_candidate.json)
- [`基础 expected-edge r9`](../results/agc_b1_expected_edge_spec_audit_20260929_r9_baseline.json)
- [`雾化 expected-edge 子集 r11`](../results/agc_b1_expected_edge_spec_audit_20260929_r11_fogging_candidate_subset.json)
- [`雾化多域闭合 r7`](../results/agc_b1_multidomain_flux_closure_20260929_r7_fogging_candidate.json)
- [`激活证据重连 r6`](../results/agc_b1_activation_evidence_reconciliation_20260929_r6_fogging_candidate.json)

历史 r5/r6 等文件保持原样。预测门槛未通过，晋级状态仍为 `hold`。
