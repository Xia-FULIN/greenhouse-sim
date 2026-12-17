# B1 结构—室外热边界方向审计（2026-09-20）

## 修正

结构候选的 `structure_outdoor_loss_w_m2` 表示从结构节点流向室外边界的正热流。此前 coupling 层将它编码为负值，同时仍使用 `thermal_structure → outdoor_air` 的源—目标方向；中央账本按源—目标归约时会把该负值解释为结构节点获得热量。

当前编码保持：

```text
value = +Q_loss
source = thermal_structure
target = outdoor_air
```

因此中央账本得到：

```text
net(thermal_structure) = -Q_loss
net(outdoor_air) = +Q_loss
```

这与聚合/多节点结构状态方程中的室外散热项一致，并没有改变 V1 默认模型的启用状态。

## 验证

- [P1 候选与中央内核测试](../../tests/test_p1_candidates.py)
- `tests/test_p1_candidates.py tests/test_v2_conservation_kernel.py`：43 passed

该修正确保通量方向和守恒账本一致，但不代表完整多节点热网络已完成 AGC 现场验证；模型状态仍为 `experimental`，晋级状态仍为 `hold`。
