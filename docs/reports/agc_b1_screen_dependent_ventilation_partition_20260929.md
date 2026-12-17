# B1 / P1 屏位依赖的屋顶通风分区候选

日期：2026-09-29  
状态：`candidate/experimental`；`promotion_status=hold`  
模型默认值、V1 和固定目标节点的既有共享通风行为保持不变。

## 问题与上游依据

本地多节点共享通风先前将整股屋顶通风固定连接到 `top_air`。这与 GreenLight Vanthoor 第 8 章的顶部空气节点结构相符，但没有表达热幕开度对屋顶通风进入主空气区或幕上空气区的分配影响。

固定版本 Greenhouses Modelica Library 的 `NaturalVentilationRate_2.mo` 将总屋顶开口流按屏幕闭合比例分配：

```text
f_top = SC * f_roof + 0.5 * f_leakage
f_air = (1 - SC) * f_roof + 0.5 * f_leakage
```

本地候选沿用这一结构，不复制 Modelica 代码，也不采用其默认几何或系数。Greenhouses 屏幕交换组件仍是独立的主空气—幕上空气边；本候选只决定室外屋顶流进入哪个空气节点。

## 本地候选实现

- `SharedAirflowFluxGenerator` 新增可选 `roof_vent_screen_partition_actuator`，只能显式选择 `energy_screen_position_pct` 或 `blackout_screen_position_pct`；默认关闭。
- 选择分流时，要求同一步提供唯一的已实现屏位状态，且主空气、幕上空气的温度、干空气、水和 CO₂库存均明确存在。缺失或非法值报错，不静默补值。
- 当前解释采用 `screen_position_pct / 100` 作为候选闭合比例。`0 means not used` 有发布元数据支持；“100%=闭合端点”和屏位对有效流阻线性的含义仍是本地候选解释，不是官方几何定义。Energy/blackout 哪一层对应上游模型中的 thermal screen 也必须由配置显式选择。
- 屋顶通风驱动力在分流模式中使用主空气温度；总流按屋顶开口流和泄漏项分配，再按每个空气节点自己的状态生成显热、水汽和 CO₂通量。每个节点的三种通量共享同一分配质量流，总分配流量与原总流相等。
- 配置和通量诊断记录屏幕选择、闭合比例、各节点质量流及方程来源。诊断明示屏位不是测得的有效开口面积。

## 核验与限制

- 共享通风、多节点热流、组合器和中央守恒求解相关测试：`121 passed`。
- 测试包含屏位 0/50/100%、总流相等、节点特定温湿/CO₂梯度、缺失/重复状态与越界屏位、以及通量通过中央求解器后干空气/水/CO₂库存闭合。
- 以上是方程结构和接口合同证据，不证明所选幕层与 AGC 真实流路一致，也不证明候选改善 AGC 预测。没有从历史温湿或 CO₂残差拟合分流比例。
- 全仓测试：`792 passed in 690.87 s`（2026-09-29）。该候选没有接入 V1 默认路径，未更改官方数据、验收阈值或模型晋级状态。

上游版本：Greenhouses Modelica Library `89ae0e8097eb0751abce2013d304fa5f9c09b885`；GreenLight `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f`。屏位语义边界见 [`AGC 顶部幕 position 语义审计`](agc_screen_position_semantics_audit_20260918.md)。

本轮工作区快照：[`agc_b0_current_snapshot_20260929_r89.json`](../results/agc_b0_current_snapshot_20260929_r89.json)，24/24 发布数据文件哈希匹配；该快照记录全仓软件回归 792 项通过，并明确正式预测验收仍未通过。
