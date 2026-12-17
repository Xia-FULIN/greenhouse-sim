# AGC 共享通风方程交叉核对与复杂度边界（r1）

日期：2026-10-20  
状态：方程级实现核对；不是 AGC 通风率辨识、物理预测验证或模型晋级。候选状态保持 `experimental / hold`。

## 本地工程问题

当前共享通风候选的屋顶窗方程是否与其固定 GreenLight / Greenhouses 参考一致；若一致，现有 AGC 数据是否足以把窗位转换成可信的有效流量？

## 来源事实

1. 固定 Greenhouses Modelica Library 版本 `89ae0e8097eb0751abce2013d304fa5f9c09b885` 的 `NaturalVentilationRate_2.mo` 对总屋顶窗面积使用
   `U_roof * (A_roof/A_floor) * C_d/2 * sqrt(abs(g*h_vent/2 * |ΔT|/T_mean + C_w*u²))`，另将泄漏项 `max(0.25,u)*c_leakage` 相加。该文件 SHA-256：`42086c42b7f64107cabf7820188726702df963f6a9eefda9e1ea92f3b1d96f68`。
2. 固定 GreenLight `e796d6d27031c61aba1cdb3bf5a5a20010ff8c8f` 的 Vanthoor 2011 Chapter 8 JSON 将屋顶项登记为 Eq. 8.65 (`fVentRoof2`)，泄漏项为 Eq. 8.71 (`fLeakage`)。来源文件 SHA-256：`55c33c3b068ef3bfcae3e3683711e7df46161724332f445fda58d44f3db4b129`。
3. Greenhouses Library 的对照实现 `NaturalVentilationRate_1.mo` 采用 De Jong (1990) 结构，以屋顶倾角、单窗长宽、迎/背风窗开启角分别构造温差项和风致项。它是另一种方程结构，不等同于聚合屋顶面积公式。

以上来源证明这些实现的方程写法和出处，不证明 AGC 隔间的几何、窗户系数、纱网阻力或真实流量。

## 本地实现核对

`greenhouse_digital_twin/climate/action_effect_models.py::shared_airflow_output` 使用

```text
sum_i[(A_i/A_floor) * opening_i * C_d/2 * sqrt(g*h*|ΔT|/(2*T_mean) + C_w*u²)]
  + max(u, 0.25)*leakage_factor
```

当迎风/背风屋顶窗开度相同，两项相加与固定来源的聚合屋顶面积表达式代数一致；新增测试 `test_shared_airflow_matches_pinned_aggregate_roof_vent_equation` 用手算关系锁定这一点。运行时仍由一个干空气质量流同时生成显热、水汽和 CO₂交换，符合共享守恒边界。

但当两侧窗位不同，本地实现是把两个有效面积贡献相加，并对两者使用同一 `C_w`、同一压差驱动项。它没有方向相关压力系数或窗户角度/屋面倾角几何。天气表虽含按北为0°顺时针的风向测量，但固定 GreenLight 聚合屋顶式只使用风速；本地候选也未使用风向。因此该候选可被称为“GreenLight/Modelica 聚合屋顶通风方程的 AGC 双窗状态扩展”，不能称为已经验证的迎风—背风压力分配模型。若需要 De Jong 双窗结构，仍缺单窗几何、屋面倾角和相应系数的 AGC 证据；不应仅因有风向字段就自行构造窗面压力。

## AGC 数据能约束什么

- 发布数据分别保留迎风/背风窗位、风速、风向、室内外温度；这是动作/边界可观测，不是空气流量观测。
- 现有共同支持审计中，迎风窗在较严格分层下的开/闭共同支持很少：每格两种状态各至少5条时仅14格、覆盖6队；至少20条时仅3格、覆盖2队。背风窗相对较好，但 n≥20 也只覆盖3队。
- 有效开窗面积、窗高、流量系数、防虫网压降和关闭窗泄漏均无 AGC 实测。参考模型系数与本地工程默认值仍是候选情景；窗面积与排放系数在方程内结构耦合。
- 已有 T6 面积倍率剖面只选择出训练条件传播误差较小的情景；assessment 隔间 RH 误差仍明显，且三个气候输出没有稳定的跨隔间增益。该剖面不是统计似然，也不能从室内残差反推真实通风率。

因此应区分：**共享同一空气流是物理/守恒结构要求；该流量的数值大小则未被当前 AGC 数据识别。**

## 工程裁决与停止规则

- 保留共享质量流结构为 `candidate/experimental`，仅用于明确参数化的情景或敏感性分析；不把当前面积倍率、有效空气体积、排放系数、风压系数、泄漏或纱网系数称为 AGC 参数。
- 继续以 V1 legacy 通风保持默认。缺少必需几何/泄漏因子时显式回退或拒绝，不以 GreenLight/Modelica 默认值暗中补全。
- 不再用同一已暴露 T6 窗口选择通风面积倍率。只有预先冻结、未参与选择的现有数据块出现稳定的 T/RH/CO₂多步增益，且对几何情景稳健、失败覆盖不退化，才重新评估候选用途；若没有可用的未参与选择块，则将结果限制为条件传播诊断，不宣称留出验证。
- 若需要方向特异双窗压力模型，最低新证据要求是可核验窗面方位/几何和可区分气流方向的观测；现有室内气候残差不足以替代这些量。

## 可复核依据

- 固定来源登记：`docs/knowledge_base/source_registry.yaml`；参数证据：`docs/knowledge_base/parameter_evidence/v2_shared_airflow_reference_seed_reconciliation_20260929.json`。
- AGC 共支持：`docs/reports/agc_t7_ventilation_window_common_support_20261020_r2.md`。
- 现有面积倍率剖面：`docs/reports/agc_shared_airflow_effective_area_profile_t6_20261020_r1.md`。
- 本地实现：`greenhouse_digital_twin/climate/action_effect_models.py`；回归锁定：`tests/test_p1_candidates.py::test_shared_airflow_matches_pinned_aggregate_roof_vent_equation`。

本交叉核对不新增预测得分、不改变任何 V1 数值结果、原始数据或晋级状态。
