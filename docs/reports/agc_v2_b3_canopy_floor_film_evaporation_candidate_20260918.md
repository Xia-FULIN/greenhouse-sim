# AGC V2 B3：冠层与地面湿膜再蒸发候选

日期：2026-09-18  
状态：`surface_film_evaporation_candidate` / `experimental` / `promotion_status=hold`  
默认路径：关闭（两个传质系数均为 `null`）；V1 与既有默认物理模型未改变

## 本次补充

在已存在的冠层、地面液膜库存上，增加显式启用的湿膜再蒸发通量。模型分别对 canopy 与 floor 使用独立传质系数，按室内空气湿度比与表面饱和湿度比之差计算潜在蒸发，并受该节点子步起始液膜库存约束：

```text
potential_evaporation = k_evap * max(0, w_sat(surface) - w_indoor)
evaporation_rate = min(potential_evaporation, film_mass_at_substep_start / dt)
```

水通量从对应表面液膜流向室内空气；相变潜热通量与其通过同一 `phase_change_id` 配对，由中央守恒求解器处理空气水汽、液膜库存及热节点更新。排液根据蒸发后的剩余液膜计算，并受剩余库存和排液时间常数限制，防止同一份水被重复蒸发、排出。候选关闭或相应系数缺省时，不生成此蒸发通量。

## 参数与来源边界

新增两个独立参数：

- `canopy_film_evaporation_transfer_kg_m2_s_per_wratio`
- `floor_film_evaporation_transfer_kg_m2_s_per_wratio`

二者的单位、参数 ID、模型绑定和来源记录已纳入统一参数索引 [r6](../results/agc_b0_unified_parameter_index_20260918_r6.json)。索引中值保持 `null`，先验范围未知，标记为 `not_AGC_calibrated` / `not_identified_from_AGC_data`；本地候选方程是工程假设，不是 GreenLight 或 Greenhouses Library 已验证的冠层/地面液膜蒸发方程移植。Greenhouses Library 的 Canopy 蒸腾及蒸汽端口仅提供过程边界和端口结构参考；其 Floor 文档没有地面水分模型。不可据此声称上游支持本地湿膜系数或 AGC 已辨识该过程。

## 验证

- 定向回归：参数索引、运行时参数溯源、多节点热通量和中央守恒测试，**87 passed**。
- 全仓库回归：`py -3.1 -m pytest -q`，**495 passed in 233.76s**。
- 固定参考知识库：`py -3.1 tools/reference_kb.py verify`，**VERIFY OK**。
- 合成通量测试覆盖库存限制、液膜到空气的水通量、潜热相变配对及水量闭合；参数来源测试确认新字段被单独登记。

## 未验证与晋级限制

没有冠层叶面或地面湿膜观测，蒸发系数、有效湿润面积、叶面边界层阻力和初始液膜状态均不可由当前 AGC 数据单独辨识。测试通过只说明软件边界、配对和守恒按实现工作，不是物理真实性、预测改善或参数校准证据。尚未完成系数敏感性、跨内部步长、长期干湿循环、独立湿度响应及留出隔间/时段验证。因此候选保持关闭、`experimental`、`promotion_status=hold`；B3/B7 门槛未因本次工程测试而通过。
