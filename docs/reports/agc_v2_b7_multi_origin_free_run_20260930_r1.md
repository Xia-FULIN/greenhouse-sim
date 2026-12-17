# AGC V2 B7 多起点自由运行筛查

运行时间：`2026-10-01T06:51:29.843410+00:00`。模型状态 `experimental`，晋级 `hold`。

## 设计与证据边界

六个团队分别运行四个预先固定的 24 小时窗口，起点为冻结截止点后第 0, 7, 14, 19 天；每个窗口内部步长 1 秒，不重叠，不拟合参数。汇总按团队×起点不加权，共最多 24 个 episode。六团队结果是补充时间窗口筛查，不是隔间留出。

验证分区是在此前检查过全季数据后冻结的，不能称为 untouched test。每行输入未来实测天气和历史设定值；其 available_time/controller_read_time 未知，所以结论只适用于该条件情景，不代表当时可操作的天气预报或控制信息。初始隐藏管温使用明确的室内气温先验。

## 状态误差：候选自由运行与 persistence

括号为有效 team-origin episode 数 n；缺失观测不填零。数值是每个时距末端误差汇总。

| 时距 | 变量 | 候选 MAE / RMSE | Persistence MAE / RMSE |
|---|---|---:|---:|
| 5m | 温度 (°C) | 1.756 / 2.066 (n=24) | 0.1958 / 0.3129 (n=24) |
| 5m | RH (百分点) | 4.696 / 6.116 (n=24) | 0.9667 / 1.532 (n=24) |
| 5m | CO₂ (ppm) | 96 / 127.9 (n=24) | 23.04 / 36.89 (n=24) |
| 5m | PAR (µmol m⁻² s⁻¹) | 77.76 / 106.2 (n=24) | 8.083 / 11.09 (n=24) |
| 30m | 温度 (°C) | 1.953 / 2.204 (n=24) | 0.5667 / 1.054 (n=24) |
| 30m | RH (百分点) | 13.82 / 16.2 (n=24) | 2.158 / 2.997 (n=24) |
| 30m | CO₂ (ppm) | 204.2 / 228 (n=24) | 63.42 / 92.75 (n=24) |
| 30m | PAR (µmol m⁻² s⁻¹) | 63.04 / 93.14 (n=24) | 13.21 / 22.61 (n=24) |
| 60m | 温度 (°C) | 1.386 / 1.666 (n=24) | 1.046 / 1.543 (n=24) |
| 60m | RH (百分点) | 17.51 / 19.65 (n=24) | 2.729 / 3.511 (n=24) |
| 60m | CO₂ (ppm) | 213.6 / 242 (n=24) | 83.29 / 108.2 (n=24) |
| 60m | PAR (µmol m⁻² s⁻¹) | 39.75 / 73.42 (n=24) | 57.75 / 81.21 (n=24) |
| 6h | 温度 (°C) | 1.036 / 1.411 (n=24) | 3.488 / 3.871 (n=24) |
| 6h | RH (百分点) | 23.88 / 25.22 (n=24) | 8.887 / 11.1 (n=24) |
| 6h | CO₂ (ppm) | 90.94 / 114.9 (n=24) | 181.6 / 215.8 (n=24) |
| 6h | PAR (µmol m⁻² s⁻¹) | 2.333 / 4.333 (n=24) | 101.8 / 126.9 (n=24) |
| 24h | 温度 (°C) | 1.64 / 2.228 (n=24) | 1.371 / 1.908 (n=24) |
| 24h | RH (百分点) | 23.66 / 27.49 (n=24) | 5.642 / 8.587 (n=24) |
| 24h | CO₂ (ppm) | 256.5 / 290.8 (n=24) | 67.58 / 107.2 (n=24) |
| 24h | PAR (µmol m⁻² s⁻¹) | 60.98 / 91.89 (n=24) | 39.62 / 70.3 (n=24) |

执行器输出同样逐团队、逐起点、逐时距保存在 JSON 中；该评分描述候选执行器生成值与观测值的差异，不等同于自由运行气候状态预测精度。

## 限制

四个时间起点只是降低单一起点偶然性的诊断扩展：同一季节、共享天气、同一控制策略和同一历史数据选择过程会使 episode 相关，24 个 episode 不能视为 24 个独立样本。未来工作若要评估真正推广能力，应冻结尚未用于选择/调参的未来季节或外部天气/隔间，并采用可用时刻的天气预报和控制输入。

### 源码指纹

- `experiments\run_v2_b7_multi_origin_free_run_screen.py`: `79fc549759c80e5ef40084b94dfce2b75be5cf305152d40a1527dca5225e1b05`
- `experiments\run_v2_b7_free_run_agc_pilot.py`: `1e340ee04d7474bdfb870267d9f3163a8002b272c40fbe942b56fccf81f5fe50`
- `experiments\run_v2_b7_temporal_free_run_screen.py`: `09c2f845a8b5bf119978eb515efa8a40a9560b1f4e95b407e3db26390aef8ff4`
- `greenhouse_digital_twin\core\v2_runtime.py`: `16a63a4edbdcfd57c4f00f1d7c7a639d2f13917e886a009c0d910d5e2099ac2a`
- `greenhouse_digital_twin\core\v2_closed_loop.py`: `e841e5ae11bb83a1eb9ef59d11310a05cd83ddc6a17075ecf5f4742a3ae89b56`
- `greenhouse_digital_twin\climate\conservation_solver.py`: `d7ef585d2082a9ee46c8dc2d1116f89fb2ca5b3dbf870407bfc7d96ad9e08024`
- `greenhouse_digital_twin\data\command_adapters.py`: `b7ee5847625c5060b51de69e65e1843eed141cac614c6107ad01a16068595b22`
- `docs\data_manifest.json`: `dd97d62745f4cf3ce1c85e46961706fde842ab6a3ded03dd62ba4ddca2b19dc8`
- `docs\results\agc_calendar_split_registry_20260918.json`: `bd3f89ef6c7f94770186a2a40f168bc47db4fe767fe84fe08855efd291e38a0a`
- `dataset\agrifusion.csv`: `6e19963780ed0b534cdeadd0d9e30c85967d49d19304abb0225f5d88ee9aa314`
- `dataset\ideas.csv`: `5f828a34a781961226a990393196843e6fec3c9b71f663312a7f0507c66eefda`
- `dataset\mugrow.csv`: `ef49f8065f5220e31e6697f467ca985b6c938c72c4a5ee2d533beb274ee4598d`
- `dataset\reference.csv`: `2aad86c83fececf647b746daaecee1087cf41d8828aa8d3de060c15f08c51cd8`
- `dataset\tomatonuts.csv`: `e0f2d974dca226657a302b04383afcd8b62fb2e44830c793edfd9f7a6415cd60`
- `dataset\trigger.csv`: `0e9ba8bd7b9a39f8b2666571796d8452d7e5eb2a6c5e3d5a7d7e2c0260b9fa7b`
