# B3 主空气观测锚定的隐藏状态初始化审计

状态：`experimental / hold`。六团队各 1 个五分钟区间；这是语义与接线诊断，不是预测验证。

较冷的幕上空气采用本地饱和湿度上限，同时保留主空气实测湿度比。总水初值由分区先验重新推算，差额只记录为起点假设变更。默认单空气均匀湿度推算库存不是全温室总水量实测。

| 团队 | 原初始化 / 候选运行 | 候选主湿度比偏移 (kg/kg) | 初始总水先验差额 (kg/m²) | 原 / 候选温度 MAE (°C) | 原 / 候选 RH MAE (百分点) |
|---|---|---:|---:|---|---|
| tomatonuts | completed / completed | -1.73472e-18 | -0.0017961908 | 4.548019379329432 / 6.588196808711668 | 12.835629553268127 / 3.471097000756572 |
| mugrow | completed / completed | 0 | 0 | 3.7497374524287856 / 4.534231938796022 | 7.344727506622512 / 10.142646428637718 |
| agrifusion | completed / completed | -1.73472e-18 | -0.0014922976 | 2.550167716076121 / 4.268152638143896 | 20.74152029070182 / 12.157123543649078 |
| reference | completed / completed | 0 | -0.0013292642 | 3.226754218805997 / 4.173090978053207 | 8.48838045225552 / 5.09925179631081 |
| ideas | completed / completed | 0 | 6.9388939e-18 | 3.9742782852542717 / 5.204262433079393 | 0.195565428836467 / 4.656040102169847 |
| trigger | completed / completed | 1.73472e-18 | 0 | 4.363115035337643 / 5.9341826369025625 | 0.967429621700596 / 6.762271885238015 |

每个 MAE 至多对应一个末端观测，不能据此选择模型优胜者；失败项保留在 JSON。

## Reference 步长压力诊断

- 1.0 s：`completed`，完成 1/1 区间；失败详情见 JSON。
- 0.25 s：`completed`，完成 1/1 区间；失败详情见 JSON。
- 10.0 s：`failed_or_partial`，完成 0/1 区间；失败详情见 JSON。

## 证据与限制

绑定全部核心 Python 源码、已导入本地依赖和六团队原始 CSV 的 SHA-256；实验开始和结束均检查一致。旧 r1 短测完整保留，其总水守恒再分配策略不能代表当前候选。

- Preserving observed main humidity corrects initialization semantics; it does not identify hidden humidity.
- Initial water prior difference is not physical flux, evaporation, drainage or filter correction.
- Fixed candidate dry-air partition/geometry and unobserved temperatures remain assumptions.
- A five-minute actual-actuator replay with future measured weather is not free-running predictive validation.
- No formal convergence tolerance, independent holdout or parameter calibration is claimed.
- Default initialization path remains selected unless opted in; whole B0-B8 acceptance remains open.
