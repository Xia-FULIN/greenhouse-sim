# AGC 温室机理闭环仿真器 V1：Goal 审计矩阵

本文件只记录当前工作区可由代码、报告或测试直接支持的状态。`已满足` 表示已有与原始 Goal 范围相匹配的证据；`部分满足` 表示功能存在但验证范围、参数状态或证据强度不足；`未满足` 表示尚未形成可审计实现。

审计日期：2026-08-27

## 总体结论

当前 Goal **未完成**。独立仿真器、AGC 数据适配、执行器命令路径、规则控制器、状态初始化、观测输出回放和基础验证工具已经存在；但正式多变量校准、参数区间、跨隔间/跨时间最终验证、预注册验收门槛和完整闭环证据链尚未完成。最新严格逐隔间留出验证显示，以其他五个隔间拟合共享参数后，在第六个隔间连续回放仍未通过温度、CO₂和长期漂移门槛，因此当前共享结构不能宣称具备跨隔间泛化能力。

### 最终流水线审计快照（2026-08-27）

最新 `run_v1_pipeline.py` 已完成全部 61 个阶段，所有阶段返回码为 0。随后重新运行的测试套件为 112/112 通过，执行器契约审计为 6/6 通过，可重复性、校准产物和交付物审计均已生成最新报告。上述结果证明实现、诊断和重生成链条可运行，但不等于模型预测验收通过。

正式验收报告仍为 `not_passed_calibration_and_validation_thresholds`；当前主要阻断是跨隔间/跨时间自由运行的温度、RH/VPD、CO₂和长期漂移指标超出预注册限制，以及资源通道仍有面积、流量或命令到质量的不可比项。候选参数和观测校正结果继续保持诊断/反馈层状态，未晋级为正式物理参数。

## 外部参考来源与本地实现边界

本项目对外部资料采取“结构参考、方程本地实现、证据分层”的原则：

| 外部来源 | 当前可核实内容 | 在本项目中的允许用途 | 当前不能声称的内容 |
|---|---|---|---|
| [GreenLight-Gym2](https://github.com/BartvLaatum/GreenLight-Gym2) | 仓库说明其是基于 GreenLight 的 Gymnasium 温室番茄强化学习环境，包含加热、CO₂施用、通风、热幕/遮光幕和补光等控制模块 | 参考状态组织、控制接口、模块划分和后续适配器边界 | 不能证明本地方程、AGC 参数或本地闭环误差已经正确；本项目未 fork、未直接运行其核心模型 |
| [KasEnergieWijzer Greenhouse Energy Guide](https://wiki.groenkennisnet.nl/space/KASE/98598913/Welcome%2Bto%2Bthe%2BGreenhouse%2BEnergy%2BGuide) | 当前可访问到能源指南入口，但本次审计抓取未获得可逐条核验的方程、参数表或版本化设备规格 | 作为热损失、通风、辐射、幕和设备能耗的工程知识检索入口；本地代码按参数注册表和 AGC 证据独立实现 | 不能把该页面泛称为当前参数的直接来源，也不能在没有具体页面/版本/单位映射时声称方程已由该指南验证 |

因此，当前参数注册表中的 `source` 和 `evidence` 字段应继续区分：AGC 观测证据、外部工程参考、模型结构假设和校准结果。外部来源没有替代 AGC 数据辨识，也没有解除当前温度、水汽和 CO₂自由运行验证失败。

## 逐项矩阵

| Goal 要求 | 状态 | 当前证据 | 未决风险 |
|---|---|---|---|
| 原始 AGC 数据不变、可校验 | 已满足 | `docs/data_manifest.json`、只读 CSV 适配器 | 需要在最终报告中重新生成并核验 manifest |
| 字段语义、单位、缺失策略可追溯 | 已满足（可选源显式保留缺失） | `data/schema_map.json`、`data/schema.py`、AGC adapter、`data_provenance_audit_v1.json`、`heating_energy_semantics_audit_v1.json` | 加热通道同时记录原始 MJ 与模型侧 MJ·m⁻² 语义；植物质量仅在部分团队可得，已标为 optional，禁止插补或未经面积/单位核验的统一映射 |
| 独立能量、水汽、CO₂和辐射模型 | 部分满足 | `climate/physics.py`、`data/schema_map.json` | 能量方程显式扣除作物蒸腾潜热，并将冷凝释放潜热回写空气节点；同时保留有效换湿增益、有效太阳热增益和观测加热能耗边界；真实回放误差仍较大 |
| 守恒项和边界诊断 | 已满足 | `update_climate_state` 的 balance diagnostics、`docs/results/conservation_audit_v1.json`、自动验收 | 当前证据覆盖代表性确定性工况；仍需在最终多变量评估中关联守恒诊断 |
| 5 分钟外部步长和内部子步 | 已满足 | `core/simulator.py`、72 个直接测试 | 仍需极端参数下稳定性测试 |
| 加热、通风、幕、LED、CO₂、灌溉执行器 | 部分满足 | `actuators/`；通风、LED、灌溉现已具备显式内部响应状态和可配置滞后参数 | 各执行器真实 AGC 延迟/容量/效率尚未正式辨识；默认零滞后仅是可审计基础假设 |
| 非法动作裁剪和诊断 | 已满足 | `actuators/base.py`、`SimulationResult.actuator_trace`、`actuator_constraint_trace_v1.json`、规则闭环资源汇总 | 观测输出路径的资源误差不能在缺少原始命令时直接估计 |
| 实际执行器输出可审计 | 已满足（命令路径） | `SimulationResult.actuator_outputs` 与逐内部子步 `actuator_trace` | 观测输出路径和命令路径仍需保持语义区分；AGC 原始命令不可由当前数据证明存在 |
| 执行器延迟、响应误差和资源审计 | 部分满足 | `docs/results/actuator_response_validation_v1.json`：覆盖 setpoint—实测输出描述性响应、命令侧模型结构及加热、照明、CO₂、灌溉和排水观测资源汇总 | AGC 没有可靠原始命令流；描述性滞后不能升级为执行器延迟校准，观测回放资源也不能与模型输出作因果误差比较 |
| 外部长波热通量接入 | 部分满足 | `Disturbance.heat_emission_w_m2`、`weather/heat_emission` 映射及 `heat_emission_candidate_validation_v1.json` | pyrgeometer 通道已可审计接入，但室外通量到室内空气节点的传递系数尚未通过完整轨迹验证；运行时基础增益保持为 0 |
| 最小作物和根区闭合 | 部分满足 | `crop/growth_state.py`、根区状态更新 | 没有直接根区水分真值；尚不是产量模型，作物参数未校准 |
| 设定值经规则控制器转为物理命令 | 已满足 | `control/rule_based_controller.py` | 统一规则不是六个团队原始策略的复原 |
| AGC setpoint/ViP 配置进入规则闭环 | 部分满足 | `control/agc_targets.py`、`agc_configured_rule_closed_loop_v1.json` | 当前仍是统一规则逻辑；灌溉策略的 shot duration 需要显式配置 |
| 状态初始化和轻量校正 | 部分满足（反馈层范围内） | `control/state_initialization.py`、`state_observer.py`、`latent_state_observer.py`、`thermal_storage_observer.py`、`assimilated_observed_output_replay_v1.json`、`latent_state_calibration_v1.json`、`joint_slow_observer_validation_v1.json` | 热储能与 CO₂/RH 慢状态联合候选可改善时间留出中的部分温度/RH 指标，但 CO₂和长期漂移仍未通过；校正回放不能替代自由运行模型验证 |
| AGC 观测输出回放 | 已满足 | `step_observed_output`、`run_observed_output_replay.py`、`observed_heating_input_validation_v1.json` | 加热能耗优先、管温代理回退；仍是边界强迫诊断，不是原始命令识别 |
| 观测动作/设备输出与命令语义分离 | 已满足 | `ObservedActuatorOutput` 与 `Action` 类型 | AGC 原始命令本身不可由当前数据证明存在 |
| 分层参数校准流程 | 部分满足 | `calibration/`、热/水汽/CO₂报告 | 多个参数命中边界，未形成最终参数配置 |
| 六隔间共享参数原则 | 部分满足 | `parameter_registry.py`、`joint_calibration_v1.json`、`joint_dynamic_candidate_validation_v1.json`、`leave_one_compartment_out_validation_v1.json`、切分工具 | 当前严格逐隔间留出中，温度 RMSE 约 2.23–3.99 °C、CO₂ RMSE 约 231–1,731 ppm、温度长期漂移约 6.64–13.69 °C；共享候选未晋升，不能用隔间内拟合替代跨隔间验证 |
| 传感器偏差单独建模 | 部分满足 | `docs/results/sensor_bias_audit_v1.json` 已审计可配对通道，但尚未应用 bias 参数 | 六个隔间缺少一致的配对传感器证据，不能强行迁移校正 |
| 参数区间或情景范围 | 部分满足 | `docs/parameter_registry_v1.json`、`docs/parameter_scenarios_v1.json` 已覆盖当前 78 个注册参数的边界、low/base/high 情景、状态和证据来源 | 当前是临时工程情景，不是正式校准后验区间或联合不确定性传播 |
| 跨隔间和跨时间验证 | 部分满足 | `experiments/run_final_evaluator.py`、`docs/results/final_evaluator_v1.json`、`docs/results/leave_one_compartment_out_validation_v1.json`、`validation/splits.py` | 已生成统一全量/时间留出和严格逐隔间留出报告，但正式自由运行联合验证仍未通过 |
| 观测动作历史回放和规则闭环回放 | 部分满足 | 观测输出回放、规则闭环探索报告 | 观测加热能耗在缺少隔间面积时不再直接驱动每平方米热方程，改用管温物理输出回退；规则闭环仍使用未校准模型，不能作为最终性能证据 |
| 有限反事实与边界测试 | 部分满足 | `validation/counterfactual.py`、LED 报告 | 结果仍是模型相对反事实，缺少校准不确定性和有效性边界 |
| 基线比较 | 已满足 | `persistence_baseline_v1.json` | 需要纳入最终统一验收报告 |
| 正式验证门槛预注册 | 部分满足 | `docs/acceptance_thresholds_v1.json` | 当前为 provisional，尚未完成最终校准后的统一验收 |
| 失败案例、未建模设备和适用边界 | 部分满足 | 设计文档和各校准报告警告 | 需要统一索引并与每个验收项关联 |
| 所有结果可由版本化代码、配置和数据重生成 | 部分满足 | manifest、`experiments/run_v1_pipeline.py`、`docs/results/v1_pipeline_run.json`、`run_reproducibility_audit.py`、JSON 报告 | 一键 pipeline 已跑通，但最终多变量校准本身仍未通过验收 |

## 最近一次可重复改进

- `docs/results/radiation_audit_v1.json` 保存了六隔间 pooled PAR 回归及共享辐射初值依据；该修正使全量观测回放的 PAR MAE 降至约 27–37 μmol·m⁻²·s⁻¹。
- `docs/results/observed_output_profile_comparison_v1.json` 比较了共享初始 profile 与热响应边界诊断 profile。该报告只使用每个隔间前 3,000 条源记录，属于探索性敏感性比较；热响应 profile 在部分隔间降低了温度 RMSE，但其参数命中边界，不能升级为正式校准结果。
- CO₂剂量换算的 AGC 有效初始值更新为 `200,000 ppm·m²/kg`，但通风和作物吸收项仍未通过结构诊断。
- CO₂剂量语义审计发现六隔间的状态 2 行仍携带正 `energy/co2_dosage`，且与累计剂量增量一致；一步校准现使用原始计量剂量，不再错误门控。观测回放仍保留显式门控开关作为诊断情景，默认关闭。
- 水汽方程已完成蒸腾通量的干空气质量换算、饱和冷凝边界和观测灌溉输入接入；加入有效换湿增益后，全量回放 RH MAE 约 13.5–22.5%，仍未通过 10% 验收门槛。
- 水汽诊断新增显式有效换湿增益，与热通风 ACH 分离；状态/通量诊断确认当前根区没有长期归零，主要偏差来自蒸腾/冠层隐状态与动态结构，而不是单纯灌溉失效。
- 热平衡新增独立 `solar_heat_gain_fraction=0.35`，不再用 PAR 光学 `cover_transmission=0.72` 直接代替空气热增益；全量观测回放温度 MAE 约 1.81–3.53 °C，部分隔间改善但仍未满足统一门槛。
- 新增 `docs/results/unmodeled_flux_diagnostic_v1.json`：使用每个隔间前 3,000 条观测做单步等效残差诊断。温度等效残差标准差约 9–40 kW·m⁻²，说明当前主要问题不能通过小幅设备增益调参解释；残差未被注入仿真器。
- 新增 `docs/results/heat_residual_transition_audit_v1.json`：按观测温度跳变幅度和加热输入语义分层审计全量单步热残差。六隔间温度观测全部位于 0.1°C 网格，但只有约 22–38% 的预测落在半个量化步长内；量化误差是贡献项而非充分解释，热输入语义、有效热容量和未观测结构热状态仍需分离辨识。
- 新增 `docs/results/thermal_input_capacity_candidate_validation_v1.json`：联合比较观测加热能量/管温代理与 1–12 MJ·m⁻²·K⁻¹ 有效热容量候选。低热容量候选改善部分 RH，但温度全量与时间留出恶化；管温代理与低热容量组合最差，所有候选保持 `not_promoted`。
- 新增 `docs/results/thermal_sensitivity_v1.json`：对六隔间进行热容量/围护热损失短窗敏感性扫描。短窗最优组合在完整轨迹和不同隔间间不稳定，因此没有被提升为共享校准参数。
- 新增可选双节点热储能结构及 `docs/results/thermal_structure_candidate_validation_v1.json`：完整轨迹上温度指标有所改善，但 RH 恶化、CO₂未共同改善，故保持 `not_promoted`；该结构当前只作为可审计诊断分支。
- 新增 `docs/results/co2_sensitivity_v1.json`：对 CO₂剂量换算和光合作用尺度进行六隔间短窗轨迹敏感性扫描，避免把单步 CO₂拟合直接当作长期共享参数。
- 新增 `docs/results/co2_candidate_validation_v1.json`：短窗最优候选在完整观测回放中出现数千 ppm 级最大漂移，因此明确不升级为共享运行参数，支持“短窗辨识不可迁移”的结构诊断。
- 数据质量检查确认所有原始时间间隔均为 300 秒，但 Reference 存在 `-10°C` 室内温度异常值；标准状态适配器现按 `schema_map.json` 的边界拒绝该类值，原始数据仍保持不变，回放分别记录 skipped/reset 与 quality-rejected 影响。
- 状态转移质量规则进一步拒绝 5 分钟内超过 5°C 的室内温度跳变；该阈值来自六隔间原始跳变分布（正常最大约 4.6°C），并在 `schema_map.json` 中显式记录。
- 重新回放后 Reference 记录 2 个单行质量拒绝和 6 个转移质量拒绝，温度长期漂移进一步降至约 13.3°C；其他隔间没有触发该转移规则，说明剩余漂移不是由这一类异常单独造成。
- 热、水汽和 CO₂校准样本构造器现在复用同一状态质量规则，避免回放过滤异常而校准仍吸收异常的证据不一致；重新生成的报告仍显示热参数边界命中、CO₂通风/光合增益命中零边界，不能升级为最终校准。
- 水汽校准网格已从 7 点加密到 41 点后，训练/时间留出得到非零且非边界候选，但跨隔间 RMSE 约 0.0092 湿度比，明显恶化；该候选不能进入共享运行参数，支持继续拆分共享结构参数与隔间作物参数。
- `docs/results/humidity_stratified_calibration_v1.json` 显示 Tomatonuts 与 MuGrow 的隔间拟合得到不同的非零蒸腾候选，且各自时间留出优于 pooled 跨隔间候选；Agrifusion 仍命中零边界。该证据支持“作物/隔间参数分层”，但不证明结构已经正确。
- `docs/parameter_registry_v1.json` 已从单一占位状态升级为逐参数记录 `status`、边界、来源和证据；当前仍没有 `calibrated` 状态参数。
- 参数注册表现覆盖当前 78 个 V1 气候、执行器、作物、根区、观测和可选热储能/有效换气结构参数；运行时 profile 已绑定这些参数，仍需正式联合校准后才可把其中任何值升级为 `calibrated`。
- 新增 `run_calibration_artifact_audit.py` 与 `calibration_artifact_audit_v1.json`：统一索引热、湿度、CO₂、联合和作物候选报告，记录源文件哈希、数据切分/验证信息、参数边界和晋升规则；当前审计通过，但运行时正式晋升仍被验收门槛阻止。
- 校准原语 `bounded_grid_calibration` 现可接收独立的留出评估器，并在训练参数选择完成后单独计算留出指标；新增回归测试防止“只记录留出窗口名称、不实际评估”的流程错误。
- 能量方程新增作物蒸腾潜热项 `latent_heat_loss_w_m2`，并通过守恒审计；完整观测回放的平均温度 RMSE 从约 `2.9542` 降至 `2.9534 °C`，说明该物理修正影响有限，不能掩盖剩余结构误差。
- 新增 `docs/results/joint_calibration_v1.json`：在共享参数约束下完成热、水汽、CO₂和辐射的一步联合候选辨识；候选在一步留出上有改善，但尚未通过自由运行转移，因此保持 `diagnostic_not_promoted`。
- 新增 `experiments/run_joint_dynamic_candidate_validation.py` 和 `docs/results/joint_dynamic_candidate_validation_v1.json`：将共享一步候选放回六团队连续轨迹，并按团队前 70%/后 30% 做时间留出；留出温度 RMSE 约 `2.24–5.24°C`、RH MAE 约 `10.37–17.40%`、CO₂ RMSE 约 `246–2751 ppm`，最大温度漂移约 `6.87–12.78°C`，未满足共同晋升条件。
- 新增 `experiments/run_horizon_error_diagnostic.py` 和 `docs/results/horizon_error_diagnostic_v1.json`：按连续运行年龄分箱统计误差；长段中 CO₂偏差和 RH 偏差持续累积，支持优先审计慢状态/边界语义，而不是继续扩大一步参数网格。该报告为诊断证据，不替代正式验收。
- 新增 `experiments/run_state_correction_gain_validation.py` 和 `docs/results/state_correction_gain_validation_v1.json`：对 `0–1` 的显式观测校正增益进行六团队时间留出比较；平均温度/RH/CO₂误差随增益下降，但增益 `0.75–1.0` 已产生数百 ppm 的状态修正，不能被当作核心机理模型性能，当前仍不晋升任何增益。
- 新增 `control/slow_bias_observer.py` 与 `experiments/run_slow_bias_observer_validation.py`：引入带衰减、上限和显式轨迹的 CO₂/RH 慢偏差候选。时间留出中平均 CO₂ RMSE 仍约 `183–232 ppm`，且 CO₂偏差多次触及 `500 ppm` 上限；该结果支持“存在未解释结构误差”，候选不晋升。
- 新增 `experiments/run_boundary_input_alignment_audit.py` 和 `docs/results/boundary_input_alignment_audit_v1.json`：对 CO₂剂量、灌溉时长和窗口开度分别比较前/当前/后行语义。CO₂当前行一步 RMSE 最优（平均 `116.25 ppm`）；窗口开度没有稳定的单一时序优胜者；灌溉时长对一步气候指标几乎无敏感性。因此保留 CO₂当前行映射，不擅自改变窗口或灌溉时序解释。
- 新增 `experiments/run_crop_profile_trajectory_validation.py` 和 `docs/results/crop_profile_trajectory_validation_v1.json`：将前 70% 选择的隔间蒸腾倍率放回连续轨迹；时间留出平均 RH MAE 降至 `8.97%`，但温度 RMSE 约 `3.07°C`、CO₂ RMSE 约 `398 ppm` 仍未共同达标。该结果支持“作物参数可按隔间表达”，但不支持晋升为正式运行配置。
- 新增 `docs/results/leave_one_compartment_out_validation_v1.json`：每次留出一个隔间，仅用其余五个隔间拟合共享气候参数，再对留出隔间进行连续观测输出回放。六个隔间均未同时通过温度、CO₂和长期漂移门槛；该结果已接入 `final_evaluator_v1.json` 和 `acceptance_audit_v1.json`，修正了“分别保留六个隔间报告即可代表跨隔间验证”的证据边界。
- 新增 `experiments/run_weather_alignment_candidate_validation.py` 和 `docs/results/weather_alignment_candidate_validation_v1.json`：对室外温度、湿度、辐射和风速的天气强迫分别测试前后 5/10 分钟时移；该报告作为天气边界语义诊断保留，不改变当前运行时基线。正式热输入语义修正后的最新全链条指标以 `final_evaluator_v1.json` 为准。
- 修正 `schema_map.json`、`ObservedActuatorOutput` 和观测回放的能耗语义：依据发布公式和逐行 CSV 身份审计，AGC `energy/energy_use.heating` 是每平方米区间 `MJ`；运行时直接将其转换为 W·m⁻²，禁止二次面积除法。照明 `energy/electricity_use.lighting` 的面积语义仍单独保留为未确认。该修正是数据/边界语义纠错，不是模型晋升。
- 新增 `control/thermal_storage_observer.py`、`run_thermal_storage_observer_validation.py` 和 `thermal_storage_observer_validation_v1.json`：热储能候选只更新隐藏结构温度，不覆盖空气温度；修正递推中的累计 bias 重复叠加错误后，末 30% 时间留出温度 RMSE 可从两节点无观测器的约 `3.203°C` 降至约 `1.484°C`，但 RH 约 `16.98%`、CO₂约 `400 ppm`，候选未晋升。
- `run_joint_slow_observer_validation.py` 已修正为同时报告校正前机理预测与校正后状态指标。窄范围测试中校正后最佳时间留出平均温度 RMSE 约 `1.381°C`、RH MAE 约 `6.06%`、CO₂ RMSE 约 `191.9 ppm`，温度长期漂移仍约 `5.98°C`；该反馈层候选仍未晋升，也不能替代跨隔间自由运行验证。
- 新增 `run_co2_residual_stratification_audit.py` 和 `co2_residual_stratification_audit_v1.json`：一步 CO₂残差在多个隔间随通风开度和 PAR 增大而呈正偏，表明当前模型在开放/有光条件下倾向低估下一时刻 CO₂；这同时可能来自有效换气、剂量换算、作物吸收或传感器语义，不能直接等价为某个参数错误。
- 新增 `run_co2_extended_candidate_validation.py` 和 `co2_extended_candidate_validation_v1.json`：将短窗口筛选出的剂量/光合作用候选放回全量与时间留出。`200,000` 剂量换算、`0.0003` 光合作用候选把全量 CO₂ RMSE 从约 `300.6` 降至 `258.9 ppm`，但时间留出仍约 `336.4 ppm`，未晋升。
- 新增可关闭的 `co2_ventilation_opening_saturation` 参数及 `co2_opening_saturation_candidate_validation_v1.json`：该结构试图表达高开度下有效 CO₂混合不再线性增长；全量最佳 CO₂ RMSE 约 `300.0 ppm`，时间留出约 `398.4 ppm`，未改善跨时间迁移，因此候选拒绝。
- 命令闭环报告新增 `observed_resource_totals` 与 `resource_comparison`：供热和照明进行了单位换算后的并列累计比较，CO₂、灌溉和排水明确标记为缺少共同命令/资源单位；因此资源验收状态为 `reported_not_fully_comparable`，不把面积或区间口径未确认的差值误称为物理误差。
- `run_agc_configured_rule_closed_loop.py` 与 `run_final_evaluator.py` 现在可独立执行，不依赖主流水线外部 `PYTHONPATH` 设置；独立入口导入路径已纳入测试/复现审计。
- 新增 `docs/results/joint_candidate_validation_v1.json`：该候选完整观测回放的平均温度 RMSE 约 `3.71°C`、平均 CO₂ RMSE 约 `1033 ppm`，均劣于当前基线，因此明确拒绝晋升。
- 新增 `experiments/run_humidity_dynamic_candidate_validation.py` 和 `docs/results/humidity_dynamic_candidate_validation_v1.json`：完整轨迹验证表明共享 4 倍蒸腾候选可降低平均 RH 误差，但仍保留显著长期漂移并至少有一个隔间未过门槛；一步分层蒸腾候选在完整轨迹上不迁移，因此两者均保持 `not_promoted`。
- 新增 `experiments/run_final_evaluator.py` 和 `docs/results/final_evaluator_v1.json`：统一汇总六隔间全量观测回放、每个隔间末 30% 时间留出、持久性基线、规则闭环和守恒证据；在能耗面积语义纠正后的当前运行时，全量平均温度 RMSE 约 `2.91°C`、RH MAE 约 `15.60%`、CO₂ RMSE 约 `301 ppm`，时间留出温度 RMSE 约 `3.19°C`，仍保持 `not_promoted`。
- 新增 `experiments/run_co2_dosage_semantic_audit.py` 和 `docs/results/co2_dosage_semantic_audit_v1.json`：六隔间均发现状态 2 行携带正剂量，且区间剂量与累计剂量增量的中位比例为 `0.000125 kg m⁻² min⁻¹`；因此校准使用原始剂量，不再用状态字段错误门控。
- 新增 `experiments/run_co2_dosage_alignment_audit.py` 和 `docs/results/co2_dosage_alignment_audit_v1.json`：比较前一行、当前行和后一行剂量对一步 CO₂预测的影响；平均 RMSE 分别为 `118.69`、`116.25` 和 `117.40 ppm`，当前行映射总体最优，未改变剂量时间语义。
- 新增 `experiments/run_co2_ventilation_candidate_validation.py` 和 `docs/results/co2_ventilation_candidate_validation_v1.json`：共享 0.5 有效换气倍率在完整回放中只带来小幅 CO₂改善，未改善完整气候向量和长期漂移，因此保持 `not_promoted`。
- 新增 `experiments/run_compartment_crop_calibration.py`、`greenhouse_digital_twin/calibration/compartment_profiles.py` 和 `docs/results/compartment_crop_calibration_v1.json`：按隔间仅调整作物蒸腾 profile，在前 70% 数据选择、后 30% 时间留出；多数隔间留出 RH 改善，但 Tomatonuts 与 IDEAS 仍超过门槛，因此保留为分层辨识证据，不写入默认 runtime。
- 新增 `docs/results/effective_thermal_ventilation_candidate_validation_v1.json`：显式开度—风速显热换气映射在短窗改善温度/CO₂，但尚未完成联合全轨迹晋升，保持 `not_promoted`。
- 新增 `docs/results/combined_climate_candidate_validation_v1.json`：4×共享蒸腾与有效显热换气候选在完整轨迹中改善 RH，但温度漂移和 CO₂时间留出仍失败，保持 `not_promoted`。
- 新增 `docs/results/co2_full_candidate_scan_v1.json` 与 `docs/results/co2_candidate_full_validation_v1.json`：短窗筛选出的 `275000` 剂量换算候选在完整回放改善 CO₂平均误差，但时间留出和长期漂移未共同满足门槛，保持 `not_promoted`。
- 修正 CO₂候选工具的参数覆盖语义：当候选修改 `co2_dosage_to_ppm_m2_kg` 时，该非默认有效换算会覆盖注册表中的显式保留效率；基线仍使用空气容量与保留效率的物理表达。修正后 `275000` 候选完整回放平均 CO₂ RMSE 约 `292.9 ppm`、时间留出约 `394.6 ppm`，仅有小幅改善，仍未晋升。
- 新增 `run_humidity_structure_candidate_validation.py` 和 `humidity_structure_candidate_validation_v1.json`：共享“有效通风换热 + 蒸腾”候选中，`ventilation_gain=20`、蒸腾 `3x` 的时间留出 RH MAE 约 `9.29%`，但温度 RMSE 约 `3.29°C`、CO₂ RMSE 约 `397.9 ppm`；说明湿度偏差可部分解释，却不能以此掩盖温度/CO₂结构误差，候选不晋升。
- 新增 `run_thermal_residual_stratification_audit.py` 与 `run_pipe_heat_gain_candidate_scan.py`：高管温区存在跨隔间正残差，但共享提高管温换热增益的扫描使短窗温度 RMSE 从 `2.599°C` 恶化到 `2.758°C`，因此拒绝统一增益补偿；下一步应检查热输入的时间语义与热容量耦合。
- 新增 `run_heating_energy_alignment_audit.py`：将已核实为每平方米区间能耗的加热通道取前一行、当前行和后一行，平均温度 RMSE 均约 `0.381°C`，没有发现一行时间错位信号。
- 新增 `run_thermal_state_candidate_validation.py` 和 `thermal_state_candidate_validation_v1.json`：无观测校正的共享两节点网格中，最佳 `11 MJ m-2 K-1` 储能容量与 `100 W m-2 K-1` 耦合使时间留出温度 RMSE 约 `3.139°C`，但 RH 约 `15.45%`、CO₂约 `397.9 ppm`、温度漂移约 `8.26°C`；慢热状态只有弱改善，未晋升。
- 新增 `run_thermal_storage_initialization_audit.py` 和 `thermal_storage_initialization_audit_v1.json`：对六个隔间首段连续轨迹施加 `-10、-5、0、+5、+10°C` 的隐藏结构温度初值偏差。平均温度 RMSE 在 72 步窗口约为 `6.00、3.03、0.64、2.97、5.88°C`，在 288 步窗口约为 `8.04、4.89、2.14、2.76、5.59°C`；初值敏感性真实存在，但结构温度未被 AGC 直接观测，无法从该审计推出可迁移初始化规则，因此保持诊断、不晋升。
- 新增 `run_substrate_thermal_initialization_candidate.py` 和 `substrate_thermal_initialization_candidate_v1.json`：用 AGC 三个基质温度探头的均值初始化可选热储能节点，完整六隔间回放的温度 RMSE 仍约为 `2.61–3.50°C`，未形成相对当前共享运行 profile 的稳定收益；该候选保持 `not_promoted`，不把基质温度直接灌入空气温度状态。
- 新增 `run_heating_energy_scale_candidate_validation.py` 和 `heating_energy_scale_candidate_validation_v1.json`：在每个团队首个约 25 小时连续观测输出窗口中验证面积参数不会再作用于已核实的每平方米通道；不同效率情景的差异仍仅作短窗筛选，所有情景均不晋升。
- 新增 `run_heating_energy_semantics_audit.py` 和 `heating_energy_semantics_audit_v1.json`：逐团队验证原始 `energy/energy_use.heating` 与发布的管轨公式完全一致（`3.6 × 2 × max(pipe−air,0) / 1000 / 12`），因此该通道是每平方米、每 5 分钟的区间 MJ。运行时已修正为直接转换为 W·m⁻²，不再进行二次面积除法；这是数据语义修正，不是热参数校准。
- 新增 `experiments/run_co2_photosynthesis_candidate_validation.py` 和 `docs/results/co2_photosynthesis_candidate_validation_v1.json`：一步 CO₂校准虽将光合作用系数推至下界，但全轨迹将其置零后 CO₂ RMSE 从 `300.8` 增至 `681.6 ppm`，时间留出增至 `988.8 ppm`；该一步候选不具备长期迁移性，运行时系数不改变。
- 新增冠层 Beer--Lambert 截获结构 `canopy_absorbed_ppfd_umol_m2_s` 和 `experiments/run_canopy_absorption_candidate_validation.py`：用显式冠层吸收 PAR 替代 `PAR × LAI` 的直接混用，并将吸收 PAR 接入光合与简化生长。系数 `0.7` 的全量 CO₂ RMSE 约 `258.4 ppm`、时间留出约 `337.7 ppm`，相对原运行基线有改善但仍超过正式门槛；由于 AGC 没有吸收 PAR 真值，候选保持 `not_promoted`，参数仍为 provisional structural prior。
- 新增 `experiments/run_residual_autocorrelation_audit.py` 和 `docs/results/residual_autocorrelation_audit_v1.json`：CO₂一步残差在六隔间普遍具有显著时间记忆（滞后 1 步约 `0.37–0.92`，滞后 1 天约 `0.25–0.62`），而温度/RH多数隔间没有同等长期记忆；下一步优先审计 CO₂传感器偏差、日周期注入/通风语义和慢状态，不把该统计诊断直接当作物理参数。
- 单步热残差分层审计在加热能耗语义修正后重新生成：高辐射、高管温或大开度区间的偏差在不同隔间间方向并不一致，没有识别出可共享推广的单一热边界倍率；结合单步温度残差较低而长时段漂移显著，当前热问题应按隐状态/长期参数可观测性处理，不再依据该分层结果直接增大热增益。
- 新增 `experiments/run_co2_sensor_dynamics_candidate.py` 和 `docs/results/co2_sensor_dynamics_candidate_v1.json`：显式一阶 CO₂观测滞后在 `alpha=0.1` 时将观测 RMSE 从 `300.8` 降至 `293.5 ppm`，时间留出从 `398.4` 降至 `388.9 ppm`，但长期漂移仍约 `1387 ppm`，且物理 CO₂状态不变；因此只保留为观测层诊断，不晋升为核心模型。
- 新增 `experiments/run_co2_sensor_timing_audit.py` 和 `docs/results/co2_sensor_timing_audit_v1.json`：对六个隔间的 CO₂相邻变化、序列相关性及其与剂量、通风开度和 PAR 的关系做边界审计。结果未形成跨隔间一致的传感器滞后或混合状态识别证据，因此不新增未证实的 CO₂混合状态；后续若要建模，应先补充受控动作或更明确的传感器/混合层数据。
- 新增可选空气—冠层两节点 CO₂混合结构 `co2_canopy_exchange_s_inv` 及 `experiments/run_co2_mixing_node_candidate_validation.py`：注入进入空气节点、光合消耗冠层节点、两节点通过显式质量交换耦合。`1/1800 s⁻¹` 候选的全量 CO₂ RMSE 约 `227.8 ppm`，`1/3600 s⁻¹` 候选的时间留出约 `288.0 ppm`，较单节点基线有所改善但仍超过 `150 ppm` 门槛；冠层节点不可观测，故候选保持 `not_promoted`，默认交换率为零。
- 新增条件未解析 CO₂ 通量候选 `experiments/run_conditioned_co2_flux_candidate_validation.py`：以冠层吸收 PAR 和开度为显式诊断输入，最佳扫描组合的时间留出 CO₂ RMSE 约 `304.0 ppm`，仍未达到 `150 ppm` 门槛；该项不归因于具体设备或传感器，保持 `not_promoted` 和默认零值。
- 新增多步共享校准入口 `experiments/run_multistep_shared_calibration.py` 和 `docs/results/multistep_shared_calibration_v1.json`：在六隔间前 70% 的固定连续窗口上进行共享参数坐标下降，训练温度/RH/CO₂指标分别约 `2.10°C`、`6.90%`、`133.9 ppm`，时间留出分别恶化至约 `3.66°C`、`7.70%`、`310.9 ppm`；该训练—留出落差证明一步拟合和局部多步拟合都不能直接作为可迁移校准，候选保持 `not_promoted`。
- 新增 `observed_co2_delivery_profile` 及 `experiments/run_co2_delivery_timing_candidate_validation.py`：在保持每个 5 分钟区间 CO₂积分剂量不变的前提下，比较均匀、前置、后置和居中释放时序。后置 profile 的时间留出 CO₂ RMSE 约 `394.1 ppm`，略优于均匀 profile 的 `398.4 ppm`，但温度、RH、VPD 和 PAR 不变且仍未通过联合门槛；该结果只证明边界时序敏感性，不能从区间剂量数据识别真实释放时序，因此保持 `not_promoted`。
- 新增 `experiments/run_co2_flux_semantics_audit.py` 和 `docs/results/co2_flux_semantics_audit_v1.json`：确认 `energy/co2_dosage` 的发布单位为 `kg m-2`、累计分钟字段不能替代区间剂量，且正剂量在 `co2_actuation_state=2` 时仍存在。当前有效换算 `200000 ppm m2 kg-1` 与物理容量 `1.8e-6 kg m-2 ppm-1` 隐含保留效率 `0.36`；该效率已作为显式共享参数接入运行时，但仍标记为 data-initialized，不能宣称已独立辨识。
- 主要回放和闭环实验现在通过 `calibration/runtime_parameters.py` 从注册表构建 simulator 参数，避免注册表与运行时默认值静默分叉。
- 已新增 `docs/results/agc_configured_rule_closed_loop_v1.json`：控制器逐时刻读取 AGC setpoint/ViP，并只向 simulator 发送物理动作；该报告明确不使用观测校正，仍属于未校准探索性闭环。
- 规则闭环报告现在同时记录累计加热能、LED电耗、CO₂请求秒数、灌溉水量和动作约束事件；本轮默认规则未配置灌溉目标，因此灌溉累计量为零是配置结果，不是 AGC 灌溉回放结果。
- 已补充 humidity-deficit 的单位换算与控制目标路径；该目标现在以 `g m-3` 保留，不再误当作 RH 百分比。
- 灌溉目标现在支持 AGC 供水间隔调度，但只有显式提供 `irrigation_shot_duration_s` 才会产生物理灌溉命令；缺失 shot duration 时保持零动作，避免把实际输出误当命令。
- 已新增 `docs/results/acceptance_audit_v1.json`，自动应用预注册阈值；当前明确为 `not_passed_calibration_and_validation_thresholds`，统一最终评估已经接入，观测回放和命令闭环仍存在未通过项。
- 已新增 `docs/parameter_scenarios_v1.json`，覆盖当前注册的热容量、围护热损失、光学、LED、CO₂剂量、观测管温映射和作物过程参数；所有范围均标记为 provisional engineering range，不能解释为统计置信区间。
- 已新增 `docs/results/reproducibility_audit_v1.json`，以相对路径和 SHA-256 固定数据 manifest、参数配置、验收报告、审计设计文档、测试源文件、核心模块和实验入口；该清单证明输入/规则/报告身份可核对，不证明验收已经通过。
- 已新增 `experiments/run_v1_pipeline.py`，提供固定顺序的 V1 校准、回放、边界测试、验收和重现性入口；支持 `--dry-run` 审计阶段顺序、可选 `--stage-timeout-s` 阶段超时，并在 `docs/results/v1_pipeline_progress.json` 保存阶段级进度和中断/超时状态，正式完成或失败记录写入 `docs/results/v1_pipeline_run.json`。
- 早期 22/23/29/35/36/37/38/39/40/41/42/43/44 阶段记录保留作为历史 provenance；当前固定入口已扩展为 61 个阶段，包含加热能耗公式语义、尺度筛选、CO₂传感器时序/动态诊断、冠层吸收、两节点混合、条件通量、多步共享校准、隔间作物 profile 轨迹候选验证、根区质量账本验证和根区排水起始候选验证。最新 61/61 阶段流水线已完成；其后补充的蒸腾系数时间留出扫描作为附加审计。正式验收仍为 `not_passed_calibration_and_validation_thresholds`，因为模型自由运行的温度、湿度、CO₂和长期漂移仍超过预注册门槛。
- 运行时注册表绑定已补齐蒸腾和光合作用参数，并通过专门测试，避免校准配置与实际 climate runtime 静默分叉。
- 新增 `docs/results/sensor_bias_audit_v1.json`，审计可直接配对的微气候/RH和重复叶温通道；当前证据不足以对六个隔间建立可迁移 bias 参数，因此报告只做诊断、不应用校正。
- 新增 `docs/results/assimilated_observed_output_replay_v1.json`，逐步记录观测校正前后指标和累计校正幅度；报告明确区分反馈条件下一步误差与独立自由运行漂移。
- 湿度动态候选验证已移到标准观测回放之后，并复用已生成的 `shared_base` 六隔间基线，只对新候选执行长轨迹回放；复用结果与标准回放逐项一致，减少流水线重复计算但不改变验证定义。
- 根区模型现在显式计算并诊断容量溢出的 `root_zone_drainage_kg_m2`，AGC 的 `water_drain/water_volume` 作为独立观测排水字段保留，不被解释为灌溉命令。
- 根区现在同时报告 `root_zone_water_balance_residual_kg_m2_s` 和 `root_zone_unmet_demand_kg_m2`，区分守恒误差与作物缺水造成的需求未满足。
- 新增 `docs/results/conservation_audit_v1.json`，并将能量、水汽、CO₂和根区水量残差纳入自动验收，而不再只依赖单元测试声明。
- 新增 `docs/results/observed_heating_input_validation_v1.json`：比较管温代理与计量加热能耗边界；短窗口平均温度 RMSE 仅小幅改善，且效率候选未形成稳定跨时间证据，因此未把效率值称为已校准参数。
- CO₂观测回放现在同时记录有效剂量增量与由 `co2_air_capacity_kg_m2_ppm` 推导的物理容量增量；物理换算候选在短窗口跨隔间验证中明显过量，因此继续保留 `200,000` 作为未校准有效情景，不将其解释为物理常数。
- 新增 `pyproject.toml` 和 `experiments/run_test_suite.py`；测试结果写入 `docs/results/test_suite_v1.json`，并作为主流水线第一阶段和 SHA-256 复现清单的一部分。测试入口现在会显式加入项目根目录，独立执行与主流水线执行保持一致；最新结果为 112 个测试通过、0 个失败。
- 新增 `core/snapshot.py`：`SimulationSnapshot` 可序列化气候、作物、根区和执行器内部状态，并在新模拟器实例中恢复；新增回归测试验证恢复后的下一步结果与原实例逐项一致。
- `GreenhouseState` 现可携带加热、通风、LED、CO₂和灌溉执行器的实际内部状态；`GreenhouseSimulator.step()` 每次从显式状态同步执行器，避免复用 simulator 实例时发生隐藏历史泄漏。新增回归测试验证污染执行器历史后，完全相同的显式输入仍产生相同结果。
- 当前设计已扩展为包含字段级数据来源/单位/类型审计、作物隔间校准、隔间作物 profile 轨迹验证、多步共享校准、隐状态动态校准、隐状态通量诊断、热残差转移审计、热输入—有效热容量联合候选、加热能耗公式语义与尺度审计、根区可观测性审计、执行器响应审计、执行器约束轨迹、漂移分解、外部长波热通量候选、有效显热换气候选、联合气候候选、CO₂完整候选、CO₂传感器时序/动态候选、CO₂空气—冠层混合候选、条件未解析 CO₂通量候选、未解析通量候选、边界输入对齐、状态校正增益、慢偏差、热储能状态观测、联合 CO₂/RH 慢状态、轨迹年龄诊断和冠层吸收候选验证的 61 阶段入口及附加验证；这些候选均保持独立报告和 `not_promoted`/`diagnostic_only` 状态，不能替代正式验收。最新 61 阶段入口已统一重跑。
- 未解析热/水汽/CO₂通量候选的完整轨迹与末 30% 时间留出比较显示，共享常数通量不能同时改善温度、湿度、CO₂和漂移；`runtime_base` 在综合留出评分中仍优于候选，因此候选保持零基线和 `not_promoted`。这支持下一步优先做带可观测驱动的结构辨识，而不是注入一个无来源的共享残差常数。
- `docs/results/drift_decomposition_v1.json` 显示独立一步预测明显优于自由运行：平均温度 RMSE 约 `0.289 °C`，而全量自由运行约 `2.953 °C`；这把后续重点收敛到隐状态初始化/演化和小偏差累计，而不是把局部一步拟合误称为最终模型验证。
- 新增 `greenhouse_digital_twin/control/latent_state_observer.py` 和 `docs/results/latent_state_calibration_v1.json`：以根区水分和生物量为两个有界隐状态坐标，LAI由注册的 SLA 派生，使用解析局部灵敏度和岭回归逐步更新，并保留有限差分审计模式。候选只改变隐状态，不覆盖温度、湿度、CO₂或 PAR；局部创新目标有所下降，但长期湿度/跨隔间结果未达到门槛，因此保持 `not_promoted`。
- 隐状态候选与原始观测回放的逐隔间比较显示：CO₂ RMSE 有所下降，但 RH MAE 在六个隔间均上升约 `3.3–9.7` 个百分点；这证明“局部 CO₂创新改善”不能作为联合气候模型晋升依据，候选保持拒绝状态。
- `docs/results/root_zone_observability_audit_v1.json` 审计了三路基质介电常数、灌溉和排水的覆盖与相关性；修正时间对齐后可见弱到中等且团队依赖的关联（例如 Tomatonuts 与灌溉约 `0.326`、MuGrow 与排水约 `0.486`），Reference 缺少三路探头。由于源元数据单位与字段语义仍存在冲突，介电常数当前只作为诊断观测，不直接转换或覆盖根区体积含水率。新增 `root_zone_balance_validation_v1.json` 后，六隔间连续观测动作回放的累计质量账本残差约为 `1e-11 kg m-2` 以内；该结果验证的是内部守恒，不是根区状态的经验标定。根区体积含水率与质量通量通过暂定 `root_zone_effective_depth_m=0.20 m` 和水密度 `1000 kg m-3` 转换。
- `docs/results/root_zone_observability_audit_v1.json` 审计了三路基质介电常数、灌溉和排水的覆盖与相关性；修正时间对齐后可见弱到中等且团队依赖的关联（例如 Tomatonuts 与灌溉约 `0.326`、MuGrow 与排水约 `0.486`），Reference 缺少三路探头。由于源元数据单位与字段语义仍存在冲突，介电常数当前只作为诊断观测，不直接转换或覆盖根区体积含水率。新增 `root_zone_balance_validation_v1.json` 后，六隔间连续观测动作回放的累计质量账本残差约为 `1e-11 kg m-2` 以内；该结果验证的是内部守恒，不是根区状态的经验标定。根区体积含水率与质量通量通过暂定 `root_zone_effective_depth_m=0.20 m` 和水密度 `1000 kg m-3` 转换。新增排水起始候选扫描并补充时间留出后，起始含水率 `0.20–0.30` 的平均 RH MAE 约 `18.52%`，优于无起始阈值的 `28.34%`，但仍未达到 `10%` 门槛；候选保持 `not_promoted`，默认 `0.20` 仅作为暂定结构先验。
- `docs/results/root_zone_observability_audit_v1.json` 审计了三路基质介电常数、灌溉和排水的覆盖与相关性；修正时间对齐后可见弱到中等且团队依赖的关联（例如 Tomatonuts 与灌溉约 `0.326`、MuGrow 与排水约 `0.486`），Reference 缺少三路探头。由于源元数据单位与字段语义仍存在冲突，介电常数当前只作为诊断观测，不直接转换或覆盖根区体积含水率。新增 `root_zone_balance_validation_v1.json` 后，六隔间连续观测动作回放的累计质量账本残差约为 `1e-11 kg m-2` 以内；该结果验证的是内部守恒，不是根区状态的经验标定。根区体积含水率与质量通量通过暂定 `root_zone_effective_depth_m=0.20 m` 和水密度 `1000 kg m-3` 转换。新增排水起始候选扫描并补充时间留出后，起始含水率 `0.20–0.30` 的平均 RH MAE 约 `18.52%`，优于无起始阈值的 `28.34%`，但仍未达到 `10%` 门槛；候选保持 `not_promoted`，默认 `0.20` 仅作为暂定结构先验。补充蒸腾系数时间留出扫描后，5×/6× 的平均 RH MAE 可低于 `10%`，但多个隔间仍超限，且温度/CO₂没有同步改善；这证明共享蒸腾增益不能单独作为正式校准解。
- 初始作物状态候选验证显示，增大初始 LAI 可降低 RH 误差，但会提高 CO₂偏差：LAI=4 的时间留出平均 RH MAE 约 `10.05%`、CO₂ RMSE 约 `401 ppm`，而 LAI=1 时分别约 `17.66%` 和 `342 ppm`。因此初始 LAI/生物量保持为有 provenance 的状态候选，不进入运行时默认 profile。
- 共享蒸腾增益与湿度换气增益联合网格的最佳时间留出平均 RH MAE 约 `9.82%`（蒸腾 6×、湿度增益 `0.0001 s-1`），但六隔间中没有任何候选全部满足 RH≤`10%`，CO₂ RMSE仍约 `338 ppm`；该结果不支持共享参数晋升，下一步需识别有限隔间异质性和未观测状态。
- 已修正 `compartment/mass.plant` 的错误语义映射：该字段是隔间总质量且团队单位不一致，现不再直接写入 `crop_biomass_kg_m2`；水汽/CO₂一步诊断暂使用无量纲固定 canopy proxy，并明确等待面积、单位和 LAI 适配。
- 新增 `experiments/run_data_provenance_audit.py` 和 `docs/results/data_provenance_audit_v1.json`：逐团队核对 CSV 适配层与 `all_teams_measurements.xlsx` 原始工作簿的字段、单位和类型；审计将“原始字段可得但适配层未统一接入”与“源字段确实缺失”分开记录。标准映射同时明确定义 `metered_observation` 与 `disturbance` 语义，避免把计量资源和外部扰动混入普通 measurement 或 derived 类别。
- AGC 原始测量工作簿现有只读 `load_team_measurements_xlsx` 适配入口，保留原始列名和数值，不执行单位转换；数据溯源审计现在对六个工作表逐一执行首行导入烟雾验证，新增测试覆盖 Agrifusion/Trigger 的团队特异植物质量字段，仍不将其提升为统一作物生物量状态。
- 状态校正回放现保存逐步 `correction_trace`，包括时间戳、校正前/后可观测状态、隐藏状态保持值及校正量；该完整轨迹纳入复现性哈希清单，摘要指标不再是唯一校正证据。
- 新增显式共享未解释热量/水汽/CO₂通量候选；训练段残差均值在六团队时间留出上没有改善联合误差，最佳候选为 `runtime_base`，因此残差项保持零值且未晋级默认运行模型。
- 修正冷凝潜热守恒缺口：过饱和水汽凝结后按 `condensation_flux × latent_heat_vaporization` 将潜热回写空气节点，并用饱和含湿量固定点迭代保持水汽边界一致；新增冷凝潜热诊断与专门回归测试。修正后的正式评估仍为诊断/未晋升状态，全量温度、RH 和 CO₂ RMSE 分别约 `2.953°C`、`16.705%` 和 `300.775 ppm`，时间留出分别约 `3.060°C`、`15.745%` 和 `398.381 ppm`。
- 冠层吸收结构接入运行基线后，最新正式评估的全量温度、RH 和 CO₂ RMSE 分别约 `2.953°C`、`17.094%` 和 `258.432 ppm`，时间留出分别约 `3.060°C`、`15.874%` 和 `337.691 ppm`；CO₂有所改善，但 RH 略有恶化，且温度、RH、CO₂和长期漂移仍未共同通过验收。
- 验证流水线新增 `--resume` 恢复入口，并将多个独立的隔间/候选长轨迹任务改为确定性并行；恢复时只跳过已成功阶段，正在运行或中断阶段会重跑并保留审计记录，避免把半套结果误记为完成。
- 命令闭环验收现在包含长期温度漂移和约束违反率；例如 Tomatonuts 温度漂移约 8.03 °C，超过预注册的 3 °C 门槛，而约束违反率为 0。
- 观测输出回放也已统一计算长期漂移；Tomatonuts 温度漂移约 14.30 °C，超过预注册门槛，进一步确认当前机理参数不能作为最终 V1 配置。
- 极端边界测试已覆盖越界动作、极端冷热/湿度/辐射/风速和 24 小时多步运行；当前状态边界与数值稳定性测试通过，越界动作产生的约束事件被显式记录。

## 当前硬性阻断项

1. 水汽已引入有效换湿增益和隔间作物 profile；共享 4 倍蒸腾候选及训练段分层 profile 可降低平均 RH 误差，但仍有时间留出/隔间失败，说明当前一阶结构、变量语义或可观测性仍有问题。
2. CO₂校准中的通风和光合作用增益命中零边界；CO₂一步残差在六隔间存在显著时间记忆，剂量转换、传感器动态、通风语义和慢状态仍需联合辨识。
3. 观测输出全量回放的未校准误差仍明显：温度 MAE 约 1.81–3.53 °C，RH MAE 约 11.6–19.9%，CO₂ MAE 约 102–292 ppm；部分 PAR 指标已进入临时门槛，但这不改变整体未通过状态。
4. 参数注册表尚未保存正式校准值、区间、来源、适用范围和校准数据版本。
5. 当前数值验收门槛仍标记为 provisional，且观测回放与规则闭环已经存在漂移失败；因此当前报告不能被解释为 Goal 通过。

6. 早期单步等效热通量诊断曾达到 kW·m⁻² 量级；管温/热量映射现已完成语义核查，但长期热漂移仍未解决，必须继续区分隐热状态、热容量和观测边界，而不能用统一热增益补偿。
7. 隐状态观测候选尚不能解释长期温度和湿度漂移；它只能作为反馈/诊断层，不能用来掩盖气候方程或观测热量边界的结构误差。
8. 热输入—有效热容量联合候选没有找到同时改善温度、RH、CO₂和时间留出的共享方案；基线参数仍是 provisional，不能称为最终校准。
9. 隐藏热储能初值对连续温度轨迹有显著影响，但缺少结构温度观测；当前只能把它作为初始化不确定性管理，不能把任意偏差或观测器反馈当作已辨识的物理状态。
10. 加热能耗通道已完成单位/公式纠错，相关 61 阶段流水线和正式验证报告已按新语义重生成；验收仍受温度、湿度、CO₂和长期漂移门槛阻断。

## 允许的下一步

- 先增加显式的未建模水汽/CO₂通量诊断，并验证其是否稳定、是否跨隔间共享；
- 核查 PAR 传输链和 LED 输出单位，再进行辐射参数校准；
- 将共享结构参数、隔间作物状态参数和传感器 bias 分开估计；
- 在获得结构温度、围护表面温度或受控热激励数据前，显式报告热储能初始化不确定性，并继续审计可观测的热输入和边界语义；
- 将最终参数、区间、数据切分、指标门槛和失败案例写入一个可重跑的验收入口。

## 不得作出的结论

- 不得称当前系统等价于 Priva 或 Hoogendoorn；
- 不得称已复原六个团队的原始控制算法；
- 不得把观测输出回放当作命令驱动闭环验证；
- 不得把边界命中的有效参数称为已校准物理参数；
- 不得把 LED 模型相对反事实称为经过实测验证的因果效果。
