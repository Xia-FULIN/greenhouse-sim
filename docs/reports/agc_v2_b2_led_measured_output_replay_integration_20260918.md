# B2 LED 实测输出到 V2 物理通量：集成审计

日期：2026-09-18  
状态：`candidate` / `experimental` / `promotion_status=hold`

## 实现边界

新增的 `--include-led-candidate` 将 AGC `compartment/lamps_activation_percentage` 实测激活率映射到现有 `LEDActionEffectFluxGenerator`，通过 `CompositeFluxGenerator` 输出三项带类型通量：

- LED 显热 → 主空气热状态；
- LED 光子 → 冠层 PAR 状态；
- LED 估算电量 → 独立 `lighting_electricity` 资源账本。

控制权限不变：这是 measured-output replay，不将实测激活率改称命令；LED 候选默认关闭，V1 与旧回放默认行为不变。回放新增 PAR 的逐区间 MAE、偏差和最大绝对误差。

## 参数来源与限制

本候选使用本地临时 LED 参数：最大电功率 `200 W/m²`、100% 激活 PPFD `180 µmol m⁻² s⁻¹`、热分数 `0.35`、效率 `1.0`、即时响应。`180` 是本地辐射审计得出的舍入 pooled activation coefficient；`200` 是容量先验；其余为本地工程占位。它们不是 GreenLight 或 Greenhouses Library 提供的 AGC 默认参数，也未作为 AGC 校准结果。GreenLight/Modelica 参考在本次只用于模块接口/方程组织背景，没有直接导入外部数值。

AGC 照明电量 `energy/electricity_use.lighting` 当前仍是计量字段，面积基准和区间/累计语义在本地 schema 中未确认；因此本实现不把估算的 J/m² 与该电表拟合或声称两者闭合。LED 短波光谱与功率的非热部分也未作完整能量分配。

## 六团队 LED 峰值短窗口诊断

复跑命令：

```powershell
C:\Users\xfl\anaconda\python.exe experiments/run_v2_agc_multinode_airflow_replay.py --intervals 2 --window-selection led_activation_peak --include-led-candidate
```

每队按自己的实测 LED 激活峰值取 2 个区间；这是动作激励窗口，不是独立留出集。六队均完成。每队 600 个一秒子步均运行 LED 候选；模型在100%激活时给出的热通量为70 W/m²、PPFD为180 µmol m⁻² s⁻¹、电耗估计为200 W/m²。

| 团队 | 峰值激活 (%) | LED 热量 (kJ/m²) | 光子剂量 (mol/m²) | 电量估计 (kJ/m²) | PAR MAE (µmol m⁻² s⁻¹) | PAR 偏差 |
|---|---:|---:|---:|---:|---:|---:|
| tomatonuts | 100 | 21.00 | 0.0540 | 60.0 | 109.0 | -109.0 |
| mugrow | 100 | 21.00 | 0.0540 | 60.0 | 128.0 | -128.0 |
| agrifusion | 100 | 21.00 | 0.0540 | 60.0 | 112.5 | -112.5 |
| reference | 75 | 15.75 | 0.0405 | 45.0 | 78.0 | -78.0 |
| ideas | 100 | 21.00 | 0.0540 | 60.0 | 111.0 | -111.0 |
| trigger | 90 | 18.90 | 0.0486 | 54.0 | 251.69 | -251.69 |

六队的负 PAR 偏差说明当前光子参数/观测映射在该窗口下仍不匹配观测。不能将差异单独归因为灯具 PPFD：窗口只有两个区间，观测点位、启动时序、区间语义、其他光源及状态边界都可能贡献残差；本次不拟合或调整参数。各队最大通量余额残差约 `1.3×10⁻⁹–1.7×10⁻⁹`，只表示中央账本按输入通量闭合。

完整逐队机器结果和生成报告：

- `docs/results/agc_v2_led_activation_peak_event_20260918_led-candidate.json`
- `docs/reports/agc_v2_led_activation_peak_event_20260918_led-candidate.md`

## 剩余断点与采用状态

- **B2 局部接入已完成：** 实测 LED 输出现在可以产生显热、冠层光子与估算电量通量，并有六团队实测输出回放；状态仍为候选。
- **不是 LED 控制响应验证：** 缺少完整原始命令链和逐条可用时间，无法由该回放识别命令到灯具的响应动态。
- **B3 尚有耦合缺口：** LED 光子进入模拟 PAR 状态，但短波模块提供给蒸腾和 Vanthoor 作物过程的辐射驱动目前仍只有太阳分量；需要进一步建立 LED 吸收 PAR 到作物/蒸腾过程的显式驱动组合，并避免重复计入太阳短波。
- **不等于全链验证：** 热分数、功率、PPFD、效率仍临时；电表口径待审计；峰值窗口不是留出集。模型维持 `experimental / hold`，V1 默认未改变。
