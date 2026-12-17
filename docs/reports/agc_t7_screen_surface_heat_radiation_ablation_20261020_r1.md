# T7 六队幕位事件：热幕表面显热/长波路径消融

六队两臂均完成：`6/6`；源 CSV 哈希匹配 manifest：`True`。

这是非物理路径诊断：从 FluxBundle 移除热幕表面对流和指定长波通量边，保留幕间热/水汽/CO₂交换。它用于与上一轮幕间交换分流对照互补，不等于完整的热阻或辐射分配消融。

| 指标 | 删除热幕表面通量边 − 保留 | 删除后更差队数 | 删除后更好队数 |
|---|---:|---:|---:|
| °C | +0.10539 | 4/6 | 2/6 |
| RH百分点 | -0.39642 | 2/6 | 4/6 |
| ppm | +4.5779 | 4/6 | 2/6 |

## 六队配对值

正 RMSE 差表示删除通量边后拟合更差；负值表示删除后拟合更好。

| 团队 | 热幕变化 pp | blackout 范围 pp | 对流/长波边删除后 ΔRMSE T °C | ΔRMSE RH pp | ΔRMSE CO₂ ppm |
|---|---:|---:|---:|---:|---:|
| tomatonuts | 77.4 | NA | +0.57755 | -2.7366 | +0.0084458 |
| mugrow | 89.7 | NA | +0.037362 | -0.18736 | -0.00040082 |
| agrifusion | 80.9 | NA | +0.087663 | +0.25785 | +0.22235 |
| reference | 85.8 | NA | -0.11586 | +0.97946 | +27.145 |
| ideas | 72.0 | NA | -0.017301 | -0.36837 | +0.094399 |
| trigger | 72.4 | NA | +0.062904 | -0.32348 | -0.0019501 |

## 边界与解释

- The filter removes complete named flux records and is nonphysical; the measured outcomes are not counterfactual truth.
- This isolates only emitted screen-surface convection and selected screen-node longwave edges, not the full screen insulation or radiation-distribution effect.
- The six short windows were selected from the same already-used dataset and are not independent validation; simultaneous actions remain co-varying.
- Hidden surface/top-air states and the underlying parameters remain scenario priors, not AGC-identified quantities.
- The score difference cannot establish causality, calibration, or model promotion; all candidates remain experimental/hold.

未据此调整默认配置；模型状态 `experimental`，晋级状态 `hold`。
