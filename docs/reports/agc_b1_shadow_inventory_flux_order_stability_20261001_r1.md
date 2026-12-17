# B1 影子库存适配器通量顺序稳定性（2026-10-01 r1）

## 发现

`InventoryState.advance_from_flux_bundle` 是迁移期 shadow/typed-update 辅助路径，不是 `V2Runtime` 的中央状态更新器。它对每个库存节点按输入记录顺序用普通 `+=` 汇总净通量，而中央 `build_flux_ledger` 已使用 `math.fsum`。使用一组刻意设置的合成近抵消通量（`+1e16`、`-1e16`、`+1` kg m⁻² s⁻¹）即可使该辅助路径按记录排列得到不同的空气水库存增量：一组顺序丢失 `+1` 项，另一组保留该项。

这些是浮点数值压力测试数值，不是物理温室工况；它证明的是排序不应影响代数归约这一软件合同。

## 修改和验证

该 shadow 路径现以 `math.fsum` 对每个节点的有符号入/出流进行稳定归约，与 V2 中央 ledger 的策略一致。新增回归断言两种记录顺序产生完全相同状态，并保留预期净增量。

```text
uv run pytest -q tests/test_v2a_contracts.py tests/test_v2_conservation_kernel.py
103 passed
```

## 边界

修改不把 shadow updater 接入 V2Runtime，不取代 CentralConservationSolver，也不改变 V1 默认路径。该测试不能证明物理通量合理、AGC 参数已校准或自由运行预测有效。模型仍为 `experimental`，晋级仍为 `hold`，B1 总体验收保持开放。
