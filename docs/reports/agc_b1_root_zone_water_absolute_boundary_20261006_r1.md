# B1 根区水库存绝对体积分数边界 r1

## 本次修正

中央守恒求解器现对已知根区水库存应用一个 fail-closed 上界：按该状态当前登记的体积含水率换算因子，体积含水率不得超过 `1 m3/m3`。提议步越界时不截断状态，而是抛出 `StateBoundaryError`，记录初值、提议值、质量上限、对应体积分数、净通量、步长和贡献通量；初始状态已经越界时也会明确报告。

此上界仅是“水体积不能超过该控制体总体积”的绝对几何界限，不代表基质孔隙率、田间持水量、饱和含水量或 AGC 实测参数。现有 `root_zone_water_capacity=0.30` 仍是 V1 暂定结构先验，没有被用作硬上界，也没有由本修正升级为已校准参数。未知根区水库存或缺少转换因子时不推导上界。

## 验证

- `python -m pytest -q tests/test_v2_conservation_kernel.py`：51 项通过。
- `python -m pytest -q tests/test_v2_conservation_kernel.py tests/test_v2_root_zone_drainage_flux.py tests/test_v2_irrigation_actuator_and_flux.py tests/test_v2_canopy_transpiration.py tests/test_v2_runtime_and_snapshot.py tests/test_v2a_contracts.py`：161 项通过。
- 当前 V1 六团队回放审计 r10：`passed_current_v1_replay_bitwise_exact`，`audit_pass=true`。
- 全仓 pytest：1,217 项通过，18 项未通过；失败均在已保存审计证据的源码 SHA-256 注册检查，拒绝把旧 `conservation_solver.py` 证据当作当前源码证据。尚未完成这些受影响的当前源码证据重跑/重捕获，因此全仓验收仍未通过。
- 新增边界测试确认：跨越 1.0 会显式失败并携带通量溯源；已有 0.30 容量先验不会被误作边界。

## 解释限制与后续

`root_zone_bulk_density_kg_m3` 参与 `water_fraction × density × effective_depth` 的转换；默认值 1000 kg/m3 看起来承担的是水质量换算密度。字段名“bulk density”可能让人误认为这是基质干容重，语义需要在后续 B0 参数字典中核实并澄清。当前上界只是沿用库存现有转换尺度的一致性保护，不能消除该参数语义风险。

当前模型仍为 `experimental`，晋级状态仍为 `hold`。本报告不声称根区参数已校准、预测性能已验证或 B1 已完成。
