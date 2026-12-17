# T7 幕间空气交换单机制消融

成对完成 6/6 队；源哈希全部匹配：True。此为同一六队幕位变化窗的条件传播，不是外部验证。

唯一改变项是幕间双向干空气交换及其共享热、水汽、CO₂混合；幕面热/长波、凝结、屋顶通风分配、天气和执行器回放保持不变。

| 团队 | 状态 | ΔRMSE T °C | ΔRMSE RH pp | ΔRMSE CO₂ ppm | 启用臂交换量 kg/m² | 关闭臂交换量 kg/m² |
|---|---|---:|---:|---:|---:|---:|
| tomatonuts | completed/completed | -1.622 | -13.73 | -77.45 | 37.776 | 0 |
| mugrow | completed/completed | -2.106 | -3.935 | +39.24 | 16.757 | 0 |
| agrifusion | completed/completed | +3.917 | +2.889 | -90.09 | 47.106 | 0 |
| reference | completed/completed | +1.319 | +2.826 | -8.625 | 27.588 | 0 |
| ideas | completed/completed | +0.5624 | -5.93 | +18.33 | 8.1878 | 0 |
| trigger | completed/completed | -1.36 | -2.701 | -27.17 | 79.811 | 0 |

ΔRMSE定义为关闭减启用，正数表示关闭臂误差更大。关闭臂的交换量应为0；它是模型消融，不表示现场幕间交换为0。非零残差、失败窗口及先验/隐藏状态限制见配套JSON。
