# AGC T7 作物蒸腾现有数据约束与复杂度停止审计（r1）

日期：2026-10-20  
范围：仅使用六队当前发布 CSV、`channel_info.json`、manifest 与本地覆盖审计；无模拟运行、参数拟合或原始数据修改。

## 决策

当前数据不支持把蒸腾质量通量或潜热通量作为逐时“已观测”目标，也不支持增加未观测的冠层温度、LAI/气孔阻力动态状态。继续将一个总蒸腾/潜热项作为有来源、成对水汽—热量的候选情景；默认模型不变。把 Agrifusion 的微气候温湿度作为局部空气观测，可用于单独检查观测模型/候选空间差异，但不能将它改名为冠层温度或蒸腾真值。

## 当前数据的直接支持

六队 CSV 与 `channel_info.json` 均通过当前 manifest 哈希核验；各队时间戳无重复，记录间隔均为 5 分钟。联合覆盖按同一团队、同一行计数，不用跨时刻拼接。

| 队伍 | 行数 | 微气候 T+RH 同时有效 | 同时有主区 T/RH、PAR、CO₂ | Plant mass 有效数（元数据单位） | Plant density 有效数 | Vivent 有效数 |
|---|---:|---:|---:|---:|---:|---:|
| Agrifusion | 22,621 | 10,190（45.0%） | 10,190 | 10,188（kg） | 4 | 21,259 |
| iDEAS | 20,317 | 0 | 0 | 0 | 3 | 0 |
| MuGrow | 20,029 | 0 | 0 | 0 | 2 | 0 |
| Reference | 21,181 | 0 | 0 | 0 | 4 | 0 |
| TomatoNuts | 22,909 | 0 | 0 | 0 | 2 | 0 |
| Trigger | 22,909 | 0 | 0 | 0 | 20,787（g） | 3 |

Agrifusion 的微气候 T/RH 有效覆盖约从 2024-09-05 16:50 到 2024-11-20 18:55；它与主区温湿度、PAR、CO₂在同一行完全重叠。这构成单队局部空气状态检查的可用数据子集，但不能证明整个赛季连续，也不能跨队外推。

## 证据事实与解释边界

- 在六队 CSV 列名和 `channel_info.json` datastream 名称中，没有找到 transpiration、evapotranspiration、latent heat 或 water-vapor-flux 直接测量字段。
- `air_temperature.microclimate` 与 `relative_humidity.microclimate` 是局部空气温度和 RH，不是叶片/冠层温度。元数据未给出足以把测点定位到特定冠层控制体的安装位置。
- Vivent 的单位为 microvolt，定义为电生理传感器；它不是水汽通量计。Plant mass 是质量测量但跨队元数据单位不同（Agrifusion kg、Trigger g），且质量增长不等于瞬时蒸腾。Plant density 虽有字段定义，六队总计仅18行有效。
- 因而，微气候和作物信号可以作局部观测/残差诊断或未来的内部预测目标；不能把它们直接代入蒸腾公式作真值，也不能用主区 RH 残差单独反演蒸腾，因为共享通风、雾化/表面蒸发、作物过程和传感差异仍然混杂。

## 已保存蒸腾系数敏感性结果的证据等级

仓库中另有 `docs/results/humidity_transpiration_holdout_candidate_validation_v1.json`，对固定系数倍数3、4、5、6记录了六队时间尾段的候选回放误差。该文件未保存输入 CSV 的 SHA-256，且这些数据已经用于本项目开发，故只能作为历史内部敏感性线索，不能当作新鲜、manifest 绑定的独立检验。其六队等权平均尾段 RMSE 中，倍数3→6的 RH 从12.983降到11.657个百分点，但温度从3.061升到3.063°C；VPD 在倍数5最低（297.605 Pa），而非倍数6（301.650 Pa）；团队最优倍数分布也不一致。该结果既没有含倍数1的明确基线，也没有证明一个蒸腾系数带来多输出联合的实用增益，因此不支持把某一倍数晋级为 AGC 参数。

## 最低复杂度与停止规则

1. 默认继续使用现有 V1 主空气基线；蒸腾只保留一个显式、成对水汽与潜热的 aggregate 候选，不另增冠温、逐时 LAI/气孔阻力或多层冠层状态。
2. Agrifusion 的 microclimate T/RH 可以作为单队可观测输出，单独报告覆盖和残差；不能把它当成跨队验证或隐藏节点状态观测。
3. 只有在预先冻结的时间块/团队条件检验中，aggregate 候选相对简单基线稳定改善主区 T/RH/VPD 等目标、且不牺牲 CO₂/能量守恒或其他输出，才继续评估系数复杂度。既有数据已暴露，结果只能称内部检验。
4. 如果改进只出现在 Agrifusion、对通风/雾化边界敏感、参数等价解改变输出排序，或跨队方向不稳定，则保留蒸腾为场景范围并停止增加状态。

模型保持 `experimental`，`promotion_status=hold`。该决定不否定蒸腾的真实生理作用，只限定在当前可见数据上的模型用途。

## 复现材料

- 审计脚本：[audit_t7_crop_transpiration_data_support.py](../../experiments/audit_t7_crop_transpiration_data_support.py)
- 实验笔记本：[agc_t7_crop_transpiration_data_support_20261020_r1.ipynb](../../experiments/notebooks/agc_t7_crop_transpiration_data_support_20261020_r1.ipynb)
- 机器结果：[agc_t7_crop_transpiration_data_support_20261020_r1.json](../results/agc_t7_crop_transpiration_data_support_20261020_r1.json)
- 源数据：六队 CSV、`channel_info.json`、`docs/data_manifest.json`。
