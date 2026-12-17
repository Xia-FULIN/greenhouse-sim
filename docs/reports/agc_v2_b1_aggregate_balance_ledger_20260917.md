# AGC V2 B1：聚合守恒残差账本

日期：2026-09-17  
范围：中央求解器每个物理子步的热量、干空气、水分和 CO₂库存残差  
状态：审计诊断增量；不改变任何物理通量方程或 V1。

## 实施

`StateAdvanceResult.conservation_residuals` 现在除逐节点残差外，增加：

- `heat:aggregate_internal_stores`：所有热节点总热储能变化率减去进入内部热节点的净热通量。
- `dry_air:aggregate_internal_stores`：所有空气分区干空气库存变化率减去分区间净转移。
- `water:aggregate_internal_stores`：空气水分与已知根区水库存变化率减去进入内部水库存的净通量（已有）。
- `co2:aggregate_internal_stores`：所有空气分区 CO₂库存变化率减去进入空气库存的净通量。

当前干空气体积固定；边界换气以等量 gross inflow/outflow 表示，所以 dry-air aggregate balance 只把分区间转移纳入库存变化，换气周转仍由 `net_air_transport_kg_m2_s` 单独记录。它不代表已建立可变总体积或压力状态。边界热量与水/CO₂输入则会进入对应库存的聚合平衡。

## 验证与限制

- 单节点边界输入与双空气节点内部交换案例均检查聚合残差接近零。
- 定向中央/多节点测试：55 项通过；全量测试：381 项通过。
- 这些残差是当前离散更新账本的自洽检查，不是独立验证方程、参数或 AGC 预测精度的证据。
- 模型状态继续为 `experimental`，晋级状态为 `hold`。
