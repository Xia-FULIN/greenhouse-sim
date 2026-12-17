# B1.1–B1.2 配置追溯与拓扑初始化门槛

日期：2026-09-18  
范围：两个显式多节点回放配置的活动参数追溯与状态初始化边界。  
结论：`B1.1 partial pass`; `B1.2 partial pass`; `B1 system acceptance open`。

## 结果

重新运行 `experiments/audit_b0_candidate_config_closure.py`，分别生成 LED 候选关闭和开启的审计。两份配置的活动数值项均没有缺失来源/单位/面积基准/参数或情景追溯记录：关闭时 219 项，开启时 231 项。但明确注册的唯一参数 ID 分别只有 139 和 145 项。其余项包含情景输入、派生容量、组件配置镜像等类别，不能仅凭字段名或值相等就视为独立参数绑定。另有 8 个几何字段中 5 个仍未知。这证明该具体 replay 配置的来源登记较完整，不证明所有 runtime 组合都已闭合。

拓扑方面，`initialize_multinode_state` 明确要求七个隐藏温度先验、幕上空气湿度/CO₂先验；启用表面水膜库存时，五个表面初始水量也必须逐项给出。中央求解器要求热状态节点与固定热拓扑一致、空气节点库存键与拓扑一致，且各节点水/CO₂/干空气库存之和与汇总库存相符。缺状态会显式失败，而不是默默复制或置零。

仍未闭合的是完整候选 episode 的统一初值登记：AGC 气候适配器的根区库存为未知；管路初始化是独立候选先验；作物状态另由作物初始化器设置。要将“完整拓扑可运行”作为门槛，必须对每个配置生成一份初值清单，逐节点指出实测、推导、文献先验、分析情景或未知，并验证各状态所有者唯一。当前不能声称完整初值已经由比赛数据识别。

## 验证

`py -3.1 -m pytest -q tests/test_v2_config_and_v1_adapter.py tests/test_v2_conservation_kernel.py tests/test_v2_multinode_thermal_flux.py`：80 项通过。覆盖配置序列化/指纹、V1 适配器拒绝有损隐藏状态、多节点初始化、库存边界及中央求解器测试；并未穷举所有运行拓扑或设备组合。完整测试套件未在本轮重跑。

逐项结果见 [机器可读门槛记录](../results/agc_b1_configuration_topology_gate_20260918.json)；两种组成的叶级审计分别见 [LED 关闭](../results/agc_b0_candidate_config_traceability_20260918_r12.json) 和 [LED 开启](../results/agc_b0_candidate_config_traceability_20260918_r12_led.json)。

## 下一步

先枚举运行时实际组合并补全稳定参数/情景 ID 和拓扑初值清单，再开展 B1.3 逐机制通量账本及事件边界恢复测试。V1 继续冻结；V2 候选继续 `experimental / hold`。工程单测与守恒闭合不等于环境预测验证。
