# B3 多层短波漫反射候选

日期：2026-09-18  
状态：`candidate / experimental`；晋级：`hold`  
默认：`single_pass`（既有模型，不变）

## 动机与边界

既有短波分配只做单程 PAR/NIR 透射、吸收和把各层反射合并到天空边界，未计算玻璃、两层幕、冠层和地面之间的重复反射。新增 `multi_layer_diffuse_candidate` 是独立 opt-in 模式。既有单程方程仍是构造函数默认，不覆盖任何冻结 V1 或既有候选结果。

候选把玻璃、节能幕、遮光幕、冠层和地面表示成一维漫射层，每层 PAR/NIR 的透射、反射、吸收分率之和必须为 1。对层界面的向下/向上辐照解一个有限线性系统，等价于求和所有重复反射；层吸收仍作为节点热通量进入同一 `FluxBundle`，向上离开玻璃的部分记为天空边界，最终由能量账本检查输入=节点吸收+天空反射。此为本地的两流候选实现，不声称逐式复制 GreenLight 或 Modelica Library 的具体方程。

幕布闭合比例用开口面积与闭合幕面并联混合的显式情景系数生成有效层光学性质。冠层采用 Beer–Lambert 拦截率；额外的冠层反射率必须由运行配置显式提供，并限制 `absorptance + reflectance ≤ 1`。余下光按该候选近似透过冠层到地面。AGC 没有提供各层方向性/双向光学测量，因此层光学参数及冠层反射率不能称为 AGC 校准值。

## 接入与回退

示意：`ShortwaveRadiationFluxGenerator(parameters, topology_id=..., optical_model="multi_layer_diffuse_candidate")`。缺少 canopy reflectance 时构造失败；不存在静默回退或隐式 GreenLight 默认值。默认 `optical_model="single_pass"` 的旧路径保留，模式名进入组件配置载荷和运行指纹，防止快照恢复时将两个光学模型混淆。

该候选只覆盖 PAR/NIR 双波段漫射反射。它不包含方向性/角度依赖、玻璃污染与入射角效应、复杂叶片/冠层散射、多次层间交换的光谱细分，也不处理 LED 光谱。输入捕获系数和外部短波仍按既有显式候选处理。

## 验证

测试使用 synthetic 层光学参数，验证：光学参数缺项拒绝；多层候选可复现地区别于单程分配；各通量非负；层间重复反射后仍满足短波能量平衡；组件配置载荷明确标记候选模式。多节点热/光通量定向测试 38 项通过；本轮全仓测试结果在最终回归完成后登记。`compileall` 通过，参考归档 `VERIFY OK`。这些工程检查不检验真实玻璃、双幕或冠层反射率，不构成 AGC 观测拟合、留出预测或晋级依据。

随后将该模式接入六团队 V2 实测执行器回放的短窗诊断，并与相同固定区间、1 s 子步的默认单程模式配对。每队 2 个区间均完成；配对器逐队确认评分时间戳列表和每项指标样本量完全一致。候选短波最大闭合残差约 `1.1e-13–2.0e-13 W m-2`，全物理通量最大残差约 `1.6e-9–2.3e-9`。本次显式烟雾情景使用 PAR/NIR 冠层反射率 `0.10/0.05`，这是 analyst-selected synthetic 值。配对表中多项残差指标在此短窗下降，但这仅是回顾性、实测执行器驱动短程回放的误差变化，不说明反射率更真实；末态某些隐藏节点温差达到约 `2.15°C`，进一步说明候选能量分配对隐藏热状态具有实质敏感性。

配对报告：[六队两区间对照](agc_v2_shortwave_mode_pair_smoke_20260918.md)；机器结果：[配对 JSON](../results/agc_v2_shortwave_mode_pair_smoke_20260918.json)；候选原始运行：[多层候选回放](agc_v2_multinode_airflow_replay_diagnostic_20260918_multilayer-shortwave_multilayer-smoke-20260918.md)。命令行入口要求模式和反射率显式指定，既有 `single_pass` 仍为默认。

证据边界：GreenLight 固定版本与 Greenhouses Modelica Library 固定版本仍是本地结构/方程参考；此候选的多层两流组合方程属于本地独立推导，数值参数全部需要逐项登记来源或明确列为 synthetic scenario。模型保持 `experimental / hold`。
