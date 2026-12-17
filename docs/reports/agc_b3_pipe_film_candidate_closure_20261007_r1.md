# B3 管路表面湿膜候选闭合 r1

## 结果

新增独立、需显式装配的 `PipeSurfaceWaterFluxGenerator` 管路表面水候选组件。它将候选管路冷凝表示为 `indoor_air → pipe_film` 内部水转移；湿膜再按显式候选系数蒸发回主空气，剩余库存按显式时间常数排向 `condensate` 边界。冷凝潜热进入管路热节点，蒸发潜热从管路节点取出。既有 `HydronicPipeFluxGenerator` 及其旧参数/测试文件保持原样，历史证据哈希不被这项新增功能扰动。

状态必须由调用方明确初始化，支持显式零库存，但不自动零填。显式装配组件时，拓扑扩展加入固定 `pipe_film` 库存节点；参数要求明确的冷凝模式、蒸发系数、排水时间常数和初值。默认 V2 配置不装配此组件，原有管路冷凝候选行为不变。

## 方程边界

- 冷凝继续使用已登记的 Greenhouses-Library/GreenLight 表面冷凝表达式，但应用于管路属于本地外推；上游方程并没有证明管路湿膜机制。
- 湿膜蒸发使用单独显式系数：`min(k_evap × A_pipe/floor × max(0, w_sat(T_pipe) − w_air), M_film/dt)`。
- 排水为 `min(max(0, M_film − M_evap)/tau_drain, max(0, M_film − M_evap)/dt)`。
- 所有系数、排水时间和初始湿膜均是研究情景；没有标为 AGC 实测、校准或后验参数。

## 验收证据

截至 2026-10-07，新组件自身的定向测试为 **4 passed**。另有既有管路、参数溯源、中央求解器/快照和 B3/B7 边界组为 **106 passed**（基于拆分前等价路径），但它不是新增独立组件的测试，也不替代下面的 4 项测试。新增断言覆盖：冷凝增加 `pipe_film` 并减少空气水库存；湿膜蒸发把水送回空气并从管路节点取走潜热；剩余湿膜进入排水边界；中央求解器残差小于测试容差；状态序列化往返保留湿膜库存；初值必须显式提供。

可复跑命令：

```powershell
uv run --extra test python -m pytest tests/test_pipe_surface_water_candidate.py -q
```

这组测试验证新组件的方程接线、状态库存和守恒合同，不验证冷凝/蒸发系数的现场真实性、管壁温度代理是否正确、AGC 冷凝/湿润量或完整自由运行预测。B3 的独立管壁/凝结证据和跨条件现场验证仍开放；`model_status=experimental`，`promotion_status=hold`。上一轮全仓 1299 项通过发生在此项代码变更之前，不能当作本次新代码的全仓结果。
