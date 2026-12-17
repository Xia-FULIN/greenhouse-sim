# AGC 现有数据边界：T1–T3 证据审计

生成时间：2026-10-20T02:11:36.599514+00:00。状态：`descriptive_boundary_and_input_support_audit`。模型 `experimental / hold`。

## T1：数据来源、用途和暴露边界

- manifest 注册文件：24；当前 SHA-256 全匹配：True。哈希只验证文件身份，不证明原始性或独立性。
- 六队 CSV、天气 CSV 和字段元数据是发布包的主要时间序列输入。随包三本 all_teams 工作簿由 `timeseries/data.py` 从六队 CSV 按列筛选生成，不是额外独立观测。
- `weather_forecast.csv` 有 valid-time，但无逐记录 issue-time/forecast vintage；当前只允许显式情景，不支持无泄漏的运行时预报评分。
- 多个历史脚本/报告已经使用同一批六队数据；新建时间块只能称内部评价，不能称全新外部留出。当前未建立逐记录、逐窗口的完整历史暴露账本。
- manifest 中未由发布 README 或可复现生成脚本确认来源的补充文件，列为 unresolved，不作测量或独立验证标签。

## T2：组件复杂度处置矩阵

| 组件 | 推荐最低表达 | 当前数据约束 | 停止增加复杂度条件 | 可支持的结论 |
|---|---|---|---|---|
| control intent / VIP / actuator | explicit observed boundary fields; surrogate control only for virtual operations | published setpoints, VIP and realized positions are distinct channels; raw command/availability semantics remain incomplete | do not estimate hidden climate-computer logic or causal actuator delay from setpoint-output correlation | historical boundary-conditioned propagation; virtual response is scenario |
| main indoor air | explicit T, water-vapor inventory and CO2 inventory; RH/VPD derived | published main air T/RH/CO2 and humidity deficit | no extra air node unless frozen multistep output improves robustly and hidden priors do not flip results | observed-state prediction subject to inputs and boundary definitions |
| roof ventilation | one shared effective dry-air flow for heat, vapor and CO2; retain lee/wind opening signals | two realized opening channels, wind, indoor/outdoor states; no effective area, Cd, height or mesh resistance | identify only effective flow/volume or CdA-like combination; aggregate sides only with declared loss | mechanism-consistent conditional exchange; absolute flow remains candidate |
| slow thermal storage | compare no added state with one aggregate structure state | indoor T, pipe temperature, cover/lighting states and outdoor forcing; hidden surface temperatures unavailable | keep aggregate capacity/time-scale only if frozen free propagation helps and initialization/prior sensitivity is bounded | effective thermal memory; no attribution to glass/floor/pipe individually |
| glass / floor / soil | effective envelope exchange and at most aggregate storage | no direct glass/floor/soil temperatures; geometry/material details incomplete | surface nodes are scenario-only unless independently constrained by output response and add stable predictive value | effective boundary response, not component temperatures |
| screens / top air | screen position affects effective optics, heat transfer and exchange; single-zone preferred baseline | screen positions measured; screen permeability, top-air T/RH not observed | top-air state only as sensitivity scenario unless improves held-out main-air outputs across prior/init range | main-zone aggregate screen effects, not top-air microclimate |
| hydronic heating | pipe-temperature boundary with effective pipe-to-air heat transfer; avoid duplicate heat pathways | pipe temperature and heating meter channels exist; pipe area/geometry and complete delivery semantics limited | do not infer delivered heat from pipe temperature alone; use effective UA only if output constrained | conditional heat response under explicit effective-transfer assumptions |
| crop transpiration / canopy | low-order vapor and latent-heat paired flux | main-air state, PAR, plant density and some biomass signals; no canopy temperature/LAI/leaf resistance ground truth | canopy temperature and detailed stomatal states remain fixed-prior scenarios unless multi-output free prediction gain is stable | aggregate crop moisture exchange with uncertainty |
| CO2 dosing and crop exchange | separate supply, shared ventilation loss, and aggregate crop net exchange | CO2 concentration and cumulative dose channels, but counter/time basis and crop exchange confounded | no per-window free uptake parameter; resolve/retain counter resets and use effective net exchange only | conditional CO2 mass-balance response; separate uptake not established |
| LED / radiation | measured lamp state plus sourced PAR/heat split as fixed scenarios | lamp activation and PAR observed; lamp spectrum/electrical-to-radiant partition incomplete | avoid lamp-temperature state; retain parameter scenarios if response not distinguishable | empirical light boundary and scenario heat partition |
| fogging | unobserved boundary scenario | no confirmed realized output in current published channels | zero and nonzero are explicit scenarios, never label zero as measured field action | scenario sensitivity only |
| irrigation / root zone | observed irrigation-duration and drainage boundaries; minimum inventory model | duration, drainage and sparse substrate channels; denominator/interval and pot-area mapping incomplete | do not add multi-compartment substrate states without stable withheld drainage/water prediction gain | accounting/conditional water response within documented event semantics |
| sensors / delay / state estimator | record physical time and unknown availability separately; estimator correction ledger | published timestamps but no record-level availability/controller-read time | latency and hidden-state correction remain scenarios; never count corrected observations as free-run accuracy | timestamp-aligned retrospective diagnostics only |
| harvest / yield / economics | use published harvest and economic files only after lineage and observation grain audit | manual harvest exists; economics and strategy-analysis lineage not fully resolved | do not use analysis outputs as independent validation labels | descriptive outcome comparison after provenance audit |

## T3：动作事件与输入支持

阈值在读取事件计数前固定；相邻有效 5 分钟变化超过阈值构成候选事件，60 分钟内连续变化合并。下表不是因果事件数，也不是独立样本量。

| 团队 | 通风事件 / 无其他动作且天气变化 | 幕布事件 / 无其他动作且天气变化 | LED事件 / 无其他动作且天气变化 | 管温边界变化 | CO₂累计计数变化（含回退） | 灌溉时长变化 | 时间异常转移数 |
|---|---:|---:|---:|---:|---:|---:|---:|
| agrifusion | 1414 / 682 | 369 / 38 | 157 / 36 | 467 | 1139 | 314 | 0 |
| ideas | 1261 / 418 | 293 / 42 | 251 / 39 | 362 | 1136 | 356 | 0 |
| mugrow | 1118 / 349 | 621 / 108 | 212 / 32 | 102 | 609 | 211 | 0 |
| reference | 1477 / 462 | 647 / 84 | 347 / 32 | 320 | 1137 | 389 | 0 |
| tomatonuts | 1239 / 439 | 625 / 124 | 321 / 21 | 884 | 1331 | 479 | 0 |
| trigger | 2031 / 522 | 922 / 107 | 225 / 7 | 822 | 886 | 372 | 0 |

### 参数组合与当前可辨识层级

- **ventilation_effective_air_exchange**：effective opening area, discharge coefficient, screen resistance, wind/stack pressure coefficient, leakage, effective mixed-air volume。individual terms unavailable; at most an effective flow-to-volume response may be compared；拟议方法：profile likelihood or bounded equivalent-fit envelope; do not report unique geometry。
- **thermal_memory_time_scale**：structure heat capacity, air-structure conductance, structure-outdoor conductance, effective envelope loss, initial hidden temperature。individual terms confounded; compare no-state vs aggregate-state predictions and target response stability；拟议方法：profile each effective combination and initial-state scenario; retain only stable held-out gain。
- **crop_water_exchange**：transpiration conductance, canopy area/LAI, VPD response, ventilation moisture exchange, unobserved fogging。not separately resolved by available channels；拟议方法：joint T/RH/CO2 residual signature and fixed-prior scenarios; no free per-window coefficients。
- **CO2_net_exchange**：dose delivery, ventilation loss, crop assimilation/respiration, counter semantics, sensor timing。strongly confounded; cumulative dose reset and interval semantics require treatment；拟议方法：separate known supply and shared flow, profile only effective residual exchange; report non-uniqueness。
- **heating_delivery**：pipe temperature, pipe area/UA, valve/water flow, pipe thermal storage, air/structure heat split。pipe temperature observed but full delivered heat and geometry not；拟议方法：effective heat-input sensitivity; avoid simultaneous duplicate heat sources。

### 解释边界

输入窗口目录用于找出当前数据中哪些动作变化值得进入后续冻结比较。‘没有其他已观测动作变化’不代表随机化或无混杂：控制反馈、VIP/命令语义、作物过程、传感器可用时间及未观测雾化仍可能共同变化。
本轮未拟合参数、未计算剖面似然、未运行新的模型轨迹，也未晋级模型。下一步应基于此目录锁定 M0–M4 比较配置与窗口，再做有界辨识；若等价参数集的输入输出响应不稳定，应按计划降级为情景或简化。

机器可读结果：`agc_existing_data_minimum_model_t1_t3_20261020_r2.json`。
